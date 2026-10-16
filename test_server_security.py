import http.client
import importlib.util
import json
import threading
import unittest
from functools import partial
from pathlib import Path
from tempfile import TemporaryDirectory


PROJECT_ROOT = Path(__file__).resolve().parent
SERVER_PATH = PROJECT_ROOT / "web" / "server.py"
SPEC = importlib.util.spec_from_file_location("vet_web_server", SERVER_PATH)
vet_server = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(vet_server)


class QuietVetWebHandler(vet_server.VetWebHandler):
    def log_message(self, format, *args):
        pass


class RecordingCaseStore(vet_server.CaseStore):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.last_due_limit = None

    def list_due_items(self, patient_id: str = "", limit: int = 100):
        self.last_due_limit = limit
        return super().list_due_items(patient_id=patient_id, limit=limit)


class ServerSecurityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp_context = TemporaryDirectory(prefix="vet-server-test-")
        cls.root = Path(cls.temp_context.name)

        allowed_files = {
            "web/index.html": "<!doctype html><title>Vet test</title>",
            "web/styles.css": "body { color: #123; }",
            "web/app.js": "window.VET_TEST = true;",
            "web/app-config.js": "window.VETAPP_CONFIG = {};",
            "web/manifest.webmanifest": "{}",
            "web/sw.js": "self.addEventListener('fetch', () => {});",
            "web/icons/app-icon.svg": "<svg xmlns='http://www.w3.org/2000/svg'/>",
            vet_server.ACTIVE_DATASET_FILENAME: "[]",
        }
        blocked_files = {
            ".git/config": "secret repository metadata",
            "package-lock.json": "{}",
            "triage_cases_server.json": "[]",
            "web/server.py": "sensitive source",
            "web/app.js.bak_ux": "sensitive backup",
            "archive.zip": "not really a zip",
        }
        for relative, content in {**allowed_files, **blocked_files}.items():
            target = cls.root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

        cls.feedback_path = cls.root / "triage_feedback_server.json"
        cls.patients_path = cls.root / "triage_patients_server.json"
        cls.cases_path = cls.root / "triage_cases_store.json"
        cls.closures_path = cls.root / "triage_case_closures_server.json"

        QuietVetWebHandler.feedback_store = vet_server.FeedbackStore(cls.feedback_path, 100)
        QuietVetWebHandler.patient_store = vet_server.PatientStore(cls.patients_path, 100)
        QuietVetWebHandler.case_store = RecordingCaseStore(cls.cases_path, 100)
        QuietVetWebHandler.closure_store = vet_server.ClosureStore(cls.closures_path, 100)

        handler = partial(QuietVetWebHandler, directory=str(cls.root))
        cls.httpd = vet_server.BoundedThreadingHTTPServer(("127.0.0.1", 0), handler)
        cls.port = cls.httpd.server_address[1]
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()
        cls.thread.join(timeout=5)
        cls.temp_context.cleanup()

    def request(self, method, path, body=None, headers=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            connection.request(method, path, body=body, headers=headers or {})
            response = connection.getresponse()
            payload = response.read()
            return response.status, dict(response.getheaders()), payload
        finally:
            connection.close()

    def request_with_duplicate_origin(self, path, body, origin):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            connection.putrequest("POST", path)
            connection.putheader("Content-Type", "application/json")
            connection.putheader("Content-Length", str(len(body)))
            connection.putheader("Origin", origin)
            connection.putheader("Origin", origin)
            connection.endheaders(body)
            response = connection.getresponse()
            payload = response.read()
            return response.status, dict(response.getheaders()), payload
        finally:
            connection.close()

    def test_allowed_static_shell_and_dataset(self):
        allowed = [
            "/web/",
            "/web/index.html?cache=off",
            "/web/styles.css",
            "/web/app.js",
            "/web/app-config.js",
            "/web/manifest.webmanifest",
            "/web/sw.js",
            "/web/icons/app-icon.svg",
            f"/{vet_server.ACTIVE_DATASET_FILENAME}",
        ]
        for path in allowed:
            with self.subTest(path=path):
                status, _headers, body = self.request("GET", path)
                self.assertEqual(status, 200)
                self.assertTrue(body)

        status, headers, body = self.request("GET", "/")
        self.assertEqual(status, 302)
        self.assertEqual(headers.get("Location"), "/web/")
        self.assertEqual(body, b"")

        status, _headers, body = self.request("HEAD", "/web/styles.css")
        self.assertEqual(status, 200)
        self.assertEqual(body, b"")

    def test_blocked_static_paths_and_traversal(self):
        blocked = [
            "/.git/config",
            "/package-lock.json",
            "/triage_cases_server.json",
            "/web/server.py",
            "/web/app.js.bak_ux",
            "/archive.zip",
            "/web/icons/",
            "/web/%2e%2e/package-lock.json",
            "/web/%2e%2e/%2e%2e/package-lock.json",
            "/web%5c..%5cpackage-lock.json",
        ]
        for path in blocked:
            with self.subTest(path=path):
                status, _headers, _body = self.request("GET", path)
                self.assertEqual(status, 404)

        status, _headers, body = self.request("HEAD", "/.git/config")
        self.assertEqual(status, 404)
        self.assertEqual(body, b"")

    def test_closure_persists_case_id_and_paging_is_bounded(self):
        direct = vet_server.sanitize_closure(
            {"case_id": " case-direct ", "final_diagnosis": "Pancreatite"}
        )
        self.assertEqual(direct["case_id"], "case-direct")

        record = {"case_id": "case-api-42", "final_diagnosis": "Pancreatite"}
        status, _headers, body = self.request(
            "POST",
            "/api/case-closures",
            body=json.dumps(record).encode("utf-8"),
            headers={"Content-Type": "application/json; charset=utf-8"},
        )
        self.assertEqual(status, 201, body.decode("utf-8", errors="replace"))

        stored = json.loads(self.closures_path.read_text(encoding="utf-8"))
        self.assertEqual(stored[-1]["case_id"], "case-api-42")

        status, _headers, body = self.request(
            "GET", "/api/case-closures?limit=999999&offset=999999"
        )
        self.assertEqual(status, 200)
        payload = json.loads(body)
        self.assertEqual(payload["limit"], vet_server.MAX_PAGE_LIMIT)
        self.assertEqual(payload["offset"], vet_server.MAX_PAGE_OFFSET)

        status, _headers, body = self.request("GET", "/api/case-closures")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["limit"], vet_server.DEFAULT_PAGE_LIMIT)

        status, _headers, body = self.request("GET", "/api/patient-cases/due")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["limit"], vet_server.DUE_PAGE_LIMIT)
        self.assertEqual(
            QuietVetWebHandler.case_store.last_due_limit, vet_server.DUE_PAGE_LIMIT
        )

    def test_json_content_type_and_body_limit_are_enforced(self):
        record = json.dumps({"case_id": "rejected", "final_diagnosis": "Pancreatite"})
        for content_type in (None, "text/plain", "application/problem+json"):
            with self.subTest(content_type=content_type):
                headers = {"Content-Type": content_type} if content_type else {}
                status, _headers, body = self.request(
                    "POST", "/api/case-closures", body=record.encode("utf-8"), headers=headers
                )
                self.assertEqual(status, 415)
                self.assertIn("application/json", json.loads(body)["error"])

        status, _headers, body = self.request(
            "POST",
            "/api/case-closures",
            body=b"{}",
            headers={
                "Content-Type": "application/json",
                "Content-Length": str(vet_server.MAX_BODY_BYTES + 1),
            },
        )
        self.assertEqual(status, 413)
        self.assertIn("troppo grande", json.loads(body)["error"])

        stored_before = len(QuietVetWebHandler.closure_store.list_items())
        malformed_or_non_objects = (b"{", b"[]", b"null", b'"testo"', b"\xff")
        for malformed in malformed_or_non_objects:
            with self.subTest(body=malformed):
                status, _headers, body = self.request(
                    "POST",
                    "/api/case-closures",
                    body=malformed,
                    headers={"Content-Type": "application/json"},
                )
                self.assertEqual(status, 400)
                self.assertIn("JSON", json.loads(body)["error"])
        self.assertEqual(len(QuietVetWebHandler.closure_store.list_items()), stored_before)

    def test_host_and_origin_must_stay_on_the_same_loopback_origin(self):
        for host in ("evil.example", "127.0.0.1.evil.example", "0.0.0.0"):
            with self.subTest(host=host):
                status, _headers, body = self.request(
                    "GET", "/web/", headers={"Host": host}
                )
                self.assertEqual(status, 421)
                self.assertIn("Host locale", json.loads(body)["error"])

        record = json.dumps({"case_id": "origin-test", "final_diagnosis": "Pancreatite"})
        valid_origin = f"http://127.0.0.1:{self.port}"
        status, _headers, body = self.request(
            "POST",
            "/api/case-closures",
            body=record.encode("utf-8"),
            headers={"Content-Type": "application/json", "Origin": valid_origin},
        )
        self.assertEqual(status, 201, body.decode("utf-8", errors="replace"))

        invalid_origins = (
            "null",
            "https://evil.example",
            f"http://localhost:{self.port}",
            "http://127.0.0.1:9",
        )
        for origin in invalid_origins:
            with self.subTest(origin=origin):
                status, _headers, body = self.request(
                    "POST",
                    "/api/case-closures",
                    body=record.encode("utf-8"),
                    headers={"Content-Type": "application/json", "Origin": origin},
                )
                self.assertEqual(status, 403)
                self.assertIn("Origin", json.loads(body)["error"])

        status, _headers, body = self.request_with_duplicate_origin(
            "/api/case-closures", record.encode("utf-8"), valid_origin
        )
        self.assertEqual(status, 403)
        self.assertIn("Origin", json.loads(body)["error"])

    def test_internal_io_errors_do_not_leak_exception_text(self):
        class FailingClosureStore:
            def append_item(self, item):
                raise OSError("SENSITIVE_PATH_C:/private/closures.json")

        original_store = QuietVetWebHandler.closure_store
        QuietVetWebHandler.closure_store = FailingClosureStore()
        try:
            record = json.dumps(
                {"case_id": "io-error", "final_diagnosis": "Pancreatite"}
            ).encode("utf-8")
            status, _headers, body = self.request(
                "POST",
                "/api/case-closures",
                body=record,
                headers={"Content-Type": "application/json"},
            )
        finally:
            QuietVetWebHandler.closure_store = original_store

        self.assertEqual(status, 500)
        self.assertEqual(json.loads(body), {"error": "Errore interno del server."})
        self.assertNotIn(b"SENSITIVE_PATH", body)

    def test_legacy_closure_without_case_id_is_not_inferred(self):
        legacy_path = self.root / "legacy_closures.json"
        legacy_path.write_text(
            json.dumps([{"closure_id": "legacy-1", "final_diagnosis": "Pancreatite"}]),
            encoding="utf-8",
        )
        legacy_store = vet_server.ClosureStore(legacy_path, 100)
        legacy = legacy_store.list_items()
        self.assertEqual(len(legacy), 1)
        self.assertNotIn("case_id", legacy[0])

    def test_non_loopback_binding_is_rejected(self):
        for allowed in ("localhost", "127.0.0.1", "127.42.0.9"):
            with self.subTest(allowed=allowed):
                self.assertEqual(vet_server.require_loopback_host(allowed), allowed)

        for blocked in (
            "",
            "0.0.0.0",
            "192.168.1.10",
            "example.test",
            "::1",
            "[::1]",
        ):
            with self.subTest(blocked=blocked):
                with self.assertRaises(ValueError):
                    vet_server.require_loopback_host(blocked)


if __name__ == "__main__":
    unittest.main()
