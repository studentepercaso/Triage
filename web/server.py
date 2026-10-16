#!/usr/bin/env python3
import argparse
import ipaddress
import json
import os
import re
import threading
import uuid
from datetime import datetime, timedelta, timezone
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse


MAX_BODY_BYTES = 1_000_000
DEFAULT_PAGE_LIMIT = 200
DUE_PAGE_LIMIT = 100
MAX_PAGE_LIMIT = 20_000
MAX_PAGE_OFFSET = 200_000

ACTIVE_DATASET_FILENAME = (
    "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_"
    "farmaci_it_repair_full_linee_guida_web.json"
)

# Il server viene avviato con la root del repository perche il dataset attivo e
# un livello sopra ``web/``. Non delegare quindi a SimpleHTTPRequestHandler la
# scelta dei file: solo la shell dell'app e quel dataset sono pubblici.
ALLOWED_STATIC_FILES = frozenset(
    {
        "/web/index.html",
        "/web/styles.css",
        "/web/app.js",
        "/web/app-config.js",
        "/web/manifest.webmanifest",
        "/web/sw.js",
        "/web/icons/app-icon.svg",
        f"/{ACTIVE_DATASET_FILENAME}",
    }
)


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def clean_text(value, max_len=4000) -> str:
    text = (value or "").__str__().strip()
    if len(text) > max_len:
        text = text[:max_len]
    return text


def require_loopback_host(host: str) -> str:
    """Accetta solo localhost o IPv4 loopback, supportati dal server corrente."""
    candidate = clean_text(host, 255)
    address_text = candidate[1:-1] if candidate.startswith("[") and candidate.endswith("]") else candidate
    if address_text.casefold() == "localhost":
        return candidate
    try:
        address = ipaddress.ip_address(address_text)
    except ValueError as exc:
        raise ValueError(
            "Host non consentito: usare localhost o un indirizzo IP di loopback."
        ) from exc
    if not isinstance(address, ipaddress.IPv4Address) or not address.is_loopback:
        raise ValueError(
            "Binding rifiutato: usare localhost o un indirizzo IPv4 di loopback."
        )
    return candidate


def loopback_host_key(host: str) -> str:
    """Forma canonica usata per confrontare Host e Origin."""
    candidate = require_loopback_host(host)
    address_text = candidate[1:-1] if candidate.startswith("[") and candidate.endswith("]") else candidate
    if address_text.casefold() == "localhost":
        return "localhost"
    return ipaddress.ip_address(address_text).compressed


# Pattern PII rimossi dai campi a testo libero (sostituiti con "[omesso]").
PII_EMAIL_RE = re.compile(r"\S+@\S+\.\S+")
# 9+ cifre anche separate da spazio/trattino/punto: telefoni (9-10 cifre) e codici
# numerici lunghi (microchip a 15 cifre). La soglia 9 lascia intatte le date
# (max 8 cifre: 01.02.2026) e le sequenze cliniche brevi (es. "PA 120 80 60").
PII_DIGITS_RE = re.compile(r"(?:\d[\s\-.]?){9,}")


def scrub_free_text(value, max_len=4000) -> str:
    text = clean_text(value, max_len)
    text = PII_EMAIL_RE.sub("[omesso]", text)
    text = PII_DIGITS_RE.sub("[omesso]", text)
    return text


def clamp_int(value, minimum: int, maximum: int, default: int) -> int:
    try:
        parsed = int(value)
    except Exception:
        return int(default)
    return max(int(minimum), min(int(maximum), parsed))


def parse_iso(value: str):
    text = clean_text(value, 64)
    if not text:
        return None
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(text)
    except Exception:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def iso_plus_days(base_iso: str, days: int) -> str:
    base = parse_iso(base_iso) or datetime.now(timezone.utc)
    out = base + timedelta(days=max(0, int(days)))
    return out.replace(microsecond=0).isoformat().replace("+00:00", "Z")


class JsonArrayStore:
    def __init__(self, path: Path, max_records: int):
        self.path = path
        self.max_records = max(100, int(max_records))
        self.lock = threading.Lock()

    def _load_unlocked(self):
        if not self.path.exists():
            return []
        try:
            with self.path.open("r", encoding="utf-8") as fh:
                data = json.load(fh)
            return data if isinstance(data, list) else []
        except Exception:
            return []

    def _write_unlocked(self, items):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(self.path.suffix + ".tmp")
        with tmp.open("w", encoding="utf-8") as fh:
            json.dump(items, fh, ensure_ascii=False, separators=(",", ":"))
        tmp.replace(self.path)


class FeedbackStore(JsonArrayStore):
    def list_items(self):
        with self.lock:
            return list(self._load_unlocked())

    def append_item(self, item):
        with self.lock:
            items = self._load_unlocked()
            items.append(item)
            if len(items) > self.max_records:
                items = items[-self.max_records :]
            self._write_unlocked(items)
            return len(items)


class PatientStore(JsonArrayStore):
    def list_items(self):
        with self.lock:
            items = list(self._load_unlocked())
        items.sort(key=lambda x: (x.get("updated_at") or x.get("created_at") or ""), reverse=True)
        return items

    def upsert_patient(self, safe_payload):
        pid = clean_text(safe_payload.get("patient_id"), 80) or f"pat-{uuid.uuid4().hex[:12]}"
        now = now_iso()

        with self.lock:
            items = self._load_unlocked()
            idx = next((i for i, rec in enumerate(items) if clean_text(rec.get("patient_id"), 80) == pid), -1)
            if idx >= 0:
                prev = items[idx]
                merged = dict(prev)
                merged.update(safe_payload)
                merged["patient_id"] = pid
                merged["created_at"] = prev.get("created_at") or now
                merged["updated_at"] = now
                items[idx] = merged
                record = merged
            else:
                record = {
                    **safe_payload,
                    "patient_id": pid,
                    "created_at": now,
                    "updated_at": now,
                }
                items.append(record)

            if len(items) > self.max_records:
                items = items[-self.max_records :]
            self._write_unlocked(items)
            return record, len(items)


class CaseStore(JsonArrayStore):
    def list_items(self, patient_id: str = ""):
        pid = clean_text(patient_id, 80)
        with self.lock:
            items = list(self._load_unlocked())
        if pid:
            items = [x for x in items if clean_text(x.get("patient_id"), 80) == pid]
        items.sort(key=lambda x: (x.get("updated_at") or x.get("created_at") or ""), reverse=True)
        return items

    def upsert_case(self, safe_payload):
        case_id = clean_text(safe_payload.get("case_id"), 120)
        if not case_id:
            raise ValueError("Campo 'case_id' obbligatorio.")

        now = now_iso()
        interval_days = clamp_int(safe_payload.get("feedback_interval_days"), 1, 180, 7)

        with self.lock:
            items = self._load_unlocked()
            idx = next((i for i, rec in enumerate(items) if clean_text(rec.get("case_id"), 120) == case_id), -1)
            if idx >= 0:
                prev = items[idx]
                merged = dict(prev)
                merged.update(safe_payload)
                merged["case_id"] = case_id
                merged["created_at"] = prev.get("created_at") or now
                merged["updated_at"] = now
                merged["last_triage_at"] = now
                merged["feedback_interval_days"] = interval_days
                merged["next_feedback_due_at"] = iso_plus_days(now, interval_days)
                merged["feedback_count"] = clamp_int(prev.get("feedback_count"), 0, 1_000_000, 0)
                items[idx] = merged
                record = merged
            else:
                record = {
                    "case_id": case_id,
                    "patient_id": clean_text(safe_payload.get("patient_id"), 80),
                    "patient_name": clean_text(safe_payload.get("patient_name"), 160),
                    "veterinarian": clean_text(safe_payload.get("veterinarian"), 160),
                    "triage_status": clean_text(safe_payload.get("triage_status"), 80) or "active",
                    "feedback_interval_days": interval_days,
                    "created_at": now,
                    "updated_at": now,
                    "last_triage_at": now,
                    "last_feedback_at": "",
                    "next_feedback_due_at": iso_plus_days(now, interval_days),
                    "feedback_count": 0,
                    "last_top_diagnosis": clean_text(safe_payload.get("last_top_diagnosis"), 260),
                    "top_candidates": safe_payload.get("top_candidates") or [],
                    "triage_snapshot": safe_payload.get("triage_snapshot") or {},
                    "notes": clean_text(safe_payload.get("notes"), 1200),
                }
                items.append(record)

            if len(items) > self.max_records:
                items = items[-self.max_records :]
            self._write_unlocked(items)
            return record, len(items)

    def mark_feedback(self, case_id: str, feedback_time: str):
        cid = clean_text(case_id, 120)
        if not cid:
            return None
        fb_time = clean_text(feedback_time, 64) or now_iso()

        with self.lock:
            items = self._load_unlocked()
            idx = next((i for i, rec in enumerate(items) if clean_text(rec.get("case_id"), 120) == cid), -1)
            if idx < 0:
                return None
            rec = dict(items[idx])
            interval_days = clamp_int(rec.get("feedback_interval_days"), 1, 180, 7)
            rec["last_feedback_at"] = fb_time
            rec["updated_at"] = fb_time
            rec["feedback_count"] = clamp_int(rec.get("feedback_count"), 0, 1_000_000, 0) + 1
            rec["next_feedback_due_at"] = iso_plus_days(fb_time, interval_days)
            items[idx] = rec
            self._write_unlocked(items)
            return rec

    def list_due_items(self, patient_id: str = "", limit: int = 100):
        items = self.list_items(patient_id=patient_id)
        now = datetime.now(timezone.utc)
        due = []
        for item in items:
            due_at = parse_iso(item.get("next_feedback_due_at", ""))
            if due_at is None:
                continue
            if due_at <= now:
                due.append(item)
        due.sort(key=lambda x: (x.get("next_feedback_due_at") or "", x.get("updated_at") or ""))
        if limit > 0:
            due = due[:limit]
        return due


class ClosureStore(JsonArrayStore):
    """Chiusure caso strutturate e de-identificate. Append-only (audit trail)."""

    def list_items(self):
        with self.lock:
            return list(self._load_unlocked())

    def append_item(self, item):
        with self.lock:
            items = self._load_unlocked()
            items.append(item)
            if len(items) > self.max_records:
                items = items[-self.max_records :]
            self._write_unlocked(items)
            return len(items)


def month_bucket(iso: str) -> str:
    dt = parse_iso(iso) or datetime.now(timezone.utc)
    return dt.strftime("%Y-%m")


def derive_quality(method: str) -> str:
    m = (method or "").lower()
    if any(k in m for k in ("istolog", "chirurg", "biops", "necrops", "lab specifico", "pcr", "coltura")):
        return "gold"
    if any(k in m for k in ("imaging", "ecograf", "radiograf", "tc", "rm", "citolog", "laborator", "lab")):
        return "silver"
    return "bronze"


def sanitize_feedback(payload):
    if not isinstance(payload, dict):
        raise ValueError("Payload non valido: atteso oggetto JSON.")

    issue_type = clean_text(payload.get("issue_type"), 120)
    case_id = clean_text(payload.get("case_id"), 120)
    if not issue_type:
        raise ValueError("Campo 'issue_type' obbligatorio.")
    if not case_id:
        raise ValueError("Campo 'case_id' obbligatorio.")

    snapshot = payload.get("triage_snapshot")
    if snapshot is None:
        snapshot = {}
    if not isinstance(snapshot, dict):
        snapshot = {}

    return {
        "server_id": f"srv-{uuid.uuid4().hex[:12]}",
        "server_received_at": now_iso(),
        "feedback_id": clean_text(payload.get("feedback_id"), 120),
        "created_at": clean_text(payload.get("created_at"), 64),
        "source": clean_text(payload.get("source"), 80),
        "veterinarian": clean_text(payload.get("veterinarian"), 160),
        "case_id": case_id,
        "entry_name": clean_text(payload.get("entry_name"), 260),
        "section_name": clean_text(payload.get("section_name"), 120),
        "outcome": clean_text(payload.get("outcome"), 60),
        "urgency_real": clean_text(payload.get("urgency_real"), 60),
        "issue_type": issue_type,
        "question_reason": clean_text(payload.get("question_reason"), 120),
        "final_diagnosis": clean_text(payload.get("final_diagnosis"), 260),
        "expected_diagnosis": clean_text(payload.get("expected_diagnosis"), 260),
        "triage_question_text": clean_text(payload.get("triage_question_text"), 600),
        "notes": clean_text(payload.get("notes"), 6000),
        "triage_snapshot": snapshot,
    }


def sanitize_patient(payload):
    if not isinstance(payload, dict):
        raise ValueError("Payload paziente non valido: atteso oggetto JSON.")
    name = clean_text(payload.get("name"), 160)
    if not name:
        raise ValueError("Campo paziente 'name' obbligatorio.")

    species = clean_text(payload.get("species"), 32).lower()
    if species not in {"dog", "cat", "other"}:
        species = "other"

    return {
        "patient_id": clean_text(payload.get("patient_id"), 80),
        "name": name,
        "owner_name": clean_text(payload.get("owner_name"), 160),
        "species": species,
        "breed": clean_text(payload.get("breed"), 120),
        "sex": clean_text(payload.get("sex"), 64),
        "age": clean_text(payload.get("age"), 80),
        "weight_kg": clean_text(payload.get("weight_kg"), 40),
        "notes": clean_text(payload.get("notes"), 1200),
        "default_feedback_interval_days": clamp_int(payload.get("default_feedback_interval_days"), 1, 180, 7),
    }


def sanitize_case(payload):
    if not isinstance(payload, dict):
        raise ValueError("Payload caso non valido: atteso oggetto JSON.")

    case_id = clean_text(payload.get("case_id"), 120)
    if not case_id:
        raise ValueError("Campo caso 'case_id' obbligatorio.")

    top_candidates = payload.get("top_candidates")
    if not isinstance(top_candidates, list):
        top_candidates = []
    safe_top = []
    for item in top_candidates[:10]:
        if not isinstance(item, dict):
            continue
        safe_top.append(
            {
                "idx": item.get("idx"),
                "name": clean_text(item.get("name"), 260),
                "probability": item.get("probability"),
                "confidence": item.get("confidence"),
            }
        )

    snapshot = payload.get("triage_snapshot")
    if not isinstance(snapshot, dict):
        snapshot = {}

    return {
        "case_id": case_id,
        "patient_id": clean_text(payload.get("patient_id"), 80),
        "patient_name": clean_text(payload.get("patient_name"), 160),
        "veterinarian": clean_text(payload.get("veterinarian"), 160),
        "triage_status": clean_text(payload.get("triage_status"), 80) or "active",
        "feedback_interval_days": clamp_int(payload.get("feedback_interval_days"), 1, 180, 7),
        "last_top_diagnosis": clean_text(payload.get("last_top_diagnosis"), 260),
        "top_candidates": safe_top,
        "triage_snapshot": snapshot,
        "notes": clean_text(payload.get("notes"), 1200),
    }


def sanitize_closure(payload):
    """Record di chiusura caso de-identificato (allowlist lato server).

    Garanzie reali:
    - allowlist per nome-campo: i campi non elencati qui vengono scartati
      (es. nome proprietario/paziente, contatti, indirizzi);
    - scrub via pattern dei campi a testo libero (note, diagnosi, razza,
      sintomi): email, sequenze telefoniche e codici numerici lunghi
      (es. microchip) sostituiti con "[omesso]".
    NON rileva nomi propri o altre PII puramente testuali: non inserirle
    nei campi liberi.
    """
    if not isinstance(payload, dict):
        raise ValueError("Payload chiusura non valido: atteso oggetto JSON.")

    case_id = clean_text(payload.get("case_id"), 120)
    if not case_id:
        raise ValueError("Campo 'case_id' obbligatorio.")

    final_dx = scrub_free_text(payload.get("final_diagnosis"), 260)
    final_db_id = clean_text(payload.get("final_diagnosis_db_id"), 80)
    if not final_db_id and not final_dx:
        raise ValueError("Serve la diagnosi finale (preferibilmente collegata a una voce del DB).")

    method = clean_text(payload.get("confirmation_method"), 160)
    # autoritativo lato server: l'eventuale confirmation_quality del client viene ignorata
    quality = derive_quality(method)

    def _strlist(key, maxn=40, maxlen=80):
        raw = payload.get(key)
        if not isinstance(raw, list):
            return []
        out = []
        for x in raw:
            t = scrub_free_text(x, maxlen)
            if t:
                out.append(t)
        return out[:maxn]

    top_candidates = payload.get("top_candidates")
    safe_top = []
    if isinstance(top_candidates, list):
        for item in top_candidates[:10]:
            if not isinstance(item, dict):
                continue
            safe_top.append({
                "idx": item.get("idx"),
                "db_id": clean_text(item.get("db_id"), 80),
                "name": clean_text(item.get("name"), 260),
                "probability": item.get("probability"),
                "confidence": item.get("confidence"),
            })

    # calcolo autoritativo lato server dei flag di hit (match per db_id, poi per nome)
    def _hit(n):
        subset = safe_top[:n]
        for c in subset:
            if final_db_id and c.get("db_id") and c["db_id"] == final_db_id:
                return True
        if final_dx:
            fl = final_dx.lower()
            for c in subset:
                if c.get("name") and c["name"].lower() == fl:
                    return True
        return False

    triage_outcome = clean_text(payload.get("triage_outcome"), 32).lower()
    if triage_outcome not in {"corretto", "parziale", "errato", "non_valutato"}:
        triage_outcome = "non_valutato"

    return {
        "closure_id": f"cl-{uuid.uuid4().hex[:12]}",
        "case_id": case_id,
        "server_received_at": now_iso(),
        "month_bucket": month_bucket(payload.get("created_at") or ""),
        "consent": payload.get("consent") is True,
        # pseudonimi (mai nomi reali)
        "clinic_id": clean_text(payload.get("clinic_id"), 64),
        "vet_id": clean_text(payload.get("vet_id"), 64),
        # segnalamento de-identificato
        "species": clean_text(payload.get("species"), 16).lower(),
        "age_bucket": clean_text(payload.get("age_bucket"), 16),
        "age_months": clamp_int(payload.get("age_months"), 0, 600, 0) or None,
        "sex": clean_text(payload.get("sex"), 24),
        "breed": scrub_free_text(payload.get("breed"), 80),
        "weight_bucket": clean_text(payload.get("weight_bucket"), 24),
        # quadro clinico normalizzato
        "first_symptom": scrub_free_text(payload.get("first_symptom"), 120),
        "present_symptoms": _strlist("present_symptoms"),
        "absent_symptoms": _strlist("absent_symptoms"),
        "tests": _strlist("tests", maxn=20),
        "duration": clean_text(payload.get("duration"), 24),
        "urgency_real": clean_text(payload.get("urgency_real"), 60),
        # esito triage e diagnosi confermata
        "top_candidates": safe_top,
        "final_diagnosis": final_dx,
        "final_diagnosis_db_id": final_db_id,
        "confirmation_method": method,
        "confirmation_quality": quality,
        "triage_outcome": triage_outcome,
        "triage_hit_top1": _hit(1),
        "triage_hit_top5": _hit(5),
        "triage_hit_top10": _hit(10),
        "outcome": clean_text(payload.get("outcome"), 60),
        # nota breve sanificata (no testo libero lungo)
        "note": scrub_free_text(payload.get("note"), 280),
    }


class VetWebHandler(SimpleHTTPRequestHandler):
    feedback_store: FeedbackStore = None
    patient_store: PatientStore = None
    case_store: CaseStore = None
    closure_store: ClosureStore = None

    def _add_security_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "SAMEORIGIN")
        self.send_header("Referrer-Policy", "strict-origin-when-cross-origin")

    def end_headers(self):
        self._add_security_headers()
        super().end_headers()

    def log_message(self, format, *args):
        super().log_message(format, *args)

    def _send_json(self, code: int, payload, pretty: bool = False):
        body = json.dumps(payload, ensure_ascii=False, indent=2 if pretty else None).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _read_json_body(self):
        raw_len = self.headers.get("Content-Length", "").strip()
        if not raw_len.isdigit():
            raise ValueError("Content-Length non valido.")
        content_len = int(raw_len)
        if content_len <= 0:
            raise ValueError("Body mancante.")
        if content_len > MAX_BODY_BYTES:
            raise ValueError("Body troppo grande.")
        raw = self.rfile.read(content_len)
        try:
            payload = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ValueError("JSON non valido.") from exc
        if not isinstance(payload, dict):
            raise ValueError("Payload non valido: atteso oggetto JSON.")
        return payload

    def _send_internal_error(self, context: str, exc: Exception):
        self.log_error("%s fallito (%s)", context, type(exc).__name__)
        return self._send_json(500, {"error": "Errore interno del server."})

    def _decoded_path(self, path: str) -> str:
        try:
            decoded = unquote(path, errors="strict")
        except (UnicodeDecodeError, UnicodeEncodeError):
            return ""
        if not decoded or "\x00" in decoded or "\\" in decoded:
            return ""
        return decoded

    def _static_target_is_safe(self, request_path: str) -> bool:
        if request_path == "/web/":
            relative = Path("web/index.html")
        elif request_path in ALLOWED_STATIC_FILES:
            relative = Path(request_path.lstrip("/"))
        else:
            return False

        root = Path(self.directory).resolve()
        target = (root / relative).resolve()
        try:
            target.relative_to(root)
        except ValueError:
            return False
        return target.is_file()

    def _redirect_to_web(self):
        self.send_response(302)
        self.send_header("Location", "/web/")
        self.send_header("Content-Length", "0")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()

    def _serve_allowed_static(self, head_only: bool = False):
        parsed = urlparse(self.path)
        request_path = self._decoded_path(parsed.path)
        if request_path in {"/", "/web"}:
            return self._redirect_to_web()
        if not self._static_target_is_safe(request_path):
            return self.send_error(404, "Risorsa non trovata.")
        if head_only:
            return super().do_HEAD()
        return super().do_GET()

    def list_directory(self, path):
        # Fail closed anche se in futuro un file index dovesse mancare.
        self.send_error(404, "Directory listing non disponibile.")
        return None

    def _is_json_request(self) -> bool:
        media_type = self.headers.get("Content-Type", "").split(";", 1)[0].strip().lower()
        return media_type == "application/json"

    def _post_body_is_too_large(self) -> bool:
        raw_len = self.headers.get("Content-Length", "").strip()
        return raw_len.isdigit() and int(raw_len) > MAX_BODY_BYTES

    def _request_authority(self):
        host_values = self.headers.get_all("Host") or []
        if len(host_values) != 1:
            raise ValueError("Header Host mancante o duplicato.")
        authority = host_values[0].strip()
        if not authority or any(ch.isspace() for ch in authority):
            raise ValueError("Header Host non valido.")
        if any(ch in authority for ch in "/\\?#@,"):
            raise ValueError("Header Host non valido.")
        parsed = urlparse(f"//{authority}")
        if not parsed.hostname or parsed.path or parsed.params or parsed.query or parsed.fragment:
            raise ValueError("Header Host non valido.")
        try:
            port = parsed.port
        except ValueError as exc:
            raise ValueError("Porta Host non valida.") from exc
        return loopback_host_key(parsed.hostname), port or 80

    def _enforce_loopback_host(self) -> bool:
        try:
            self._request_authority()
        except ValueError:
            self._send_json(421, {"error": "Host locale non valido."})
            return False
        return True

    def _enforce_same_origin_if_present(self) -> bool:
        origin_values = self.headers.get_all("Origin") or []
        if not origin_values:
            return True
        if len(origin_values) != 1:
            self._send_json(403, {"error": "Origin non consentita."})
            return False
        origin = origin_values[0].strip()
        try:
            if any(ch.isspace() for ch in origin) or "," in origin:
                raise ValueError("Origin non valido.")
            parsed = urlparse(origin)
            if (
                parsed.scheme.casefold() != "http"
                or not parsed.hostname
                or parsed.username is not None
                or parsed.password is not None
                or parsed.path not in {"", "/"}
                or parsed.params
                or parsed.query
                or parsed.fragment
            ):
                raise ValueError("Origin non valido.")
            try:
                origin_port = parsed.port or 80
            except ValueError as exc:
                raise ValueError("Porta Origin non valida.") from exc
            request_host, request_port = self._request_authority()
            origin_host = loopback_host_key(parsed.hostname)
            if (origin_host, origin_port) != (request_host, request_port):
                raise ValueError("Origin non corrispondente.")
        except ValueError:
            self._send_json(403, {"error": "Origin non consentita."})
            return False
        return True

    def _is_feedback_api(self, path: str) -> bool:
        return path.rstrip("/") == "/api/triage-feedback"

    def _is_patients_api(self, path: str) -> bool:
        return path.rstrip("/") == "/api/patients"

    def _is_cases_api(self, path: str) -> bool:
        return path.rstrip("/") == "/api/patient-cases"

    def _is_cases_due_api(self, path: str) -> bool:
        return path.rstrip("/") == "/api/patient-cases/due"

    def _is_closures_api(self, path: str) -> bool:
        return path.rstrip("/") == "/api/case-closures"

    def do_OPTIONS(self):
        if not self._enforce_loopback_host():
            return
        parsed = urlparse(self.path)
        if not any(
            check(parsed.path)
            for check in (
                self._is_feedback_api,
                self._is_patients_api,
                self._is_cases_api,
                self._is_closures_api,
            )
        ):
            return self.send_error(404, "Endpoint non trovato.")
        if not self._enforce_same_origin_if_present():
            return
        self.send_response(204)
        self.send_header("Allow", "GET,POST,OPTIONS")
        self.end_headers()

    def do_GET(self):
        if not self._enforce_loopback_host():
            return
        parsed = urlparse(self.path)
        if self._is_closures_api(parsed.path):
            return self._handle_closures_get(parsed)
        if self._is_cases_due_api(parsed.path):
            return self._handle_cases_due_get(parsed)
        if self._is_cases_api(parsed.path):
            return self._handle_cases_get(parsed)
        if self._is_patients_api(parsed.path):
            return self._handle_patients_get(parsed)
        if self._is_feedback_api(parsed.path):
            return self._handle_feedback_get(parsed)
        return self._serve_allowed_static()

    def do_HEAD(self):
        if not self._enforce_loopback_host():
            return
        return self._serve_allowed_static(head_only=True)

    def do_POST(self):
        if not self._enforce_loopback_host():
            return
        parsed = urlparse(self.path)
        handler = None
        if self._is_feedback_api(parsed.path):
            handler = self._handle_feedback_post
        elif self._is_patients_api(parsed.path):
            handler = self._handle_patients_post
        elif self._is_cases_api(parsed.path):
            handler = self._handle_cases_post
        elif self._is_closures_api(parsed.path):
            handler = self._handle_closures_post
        if handler is None:
            return self.send_error(404, "Endpoint non trovato.")
        if not self._enforce_same_origin_if_present():
            return
        if not self._is_json_request():
            return self._send_json(415, {"error": "Content-Type richiesto: application/json."})
        if self._post_body_is_too_large():
            return self._send_json(413, {"error": "Body troppo grande."})
        return handler()

    def _parse_paging(self, parsed, default_limit: int = DEFAULT_PAGE_LIMIT):
        query = parse_qs(parsed.query or "")
        try:
            limit = int(query.get("limit", ["0"])[0] or 0)
        except Exception:
            limit = 0
        try:
            offset = int(query.get("offset", ["0"])[0] or 0)
        except Exception:
            offset = 0
        safe_default = min(max(1, int(default_limit)), MAX_PAGE_LIMIT)
        if limit <= 0:
            limit = safe_default
        return query, min(limit, MAX_PAGE_LIMIT), min(max(0, offset), MAX_PAGE_OFFSET)

    def _handle_feedback_get(self, parsed):
        if self.feedback_store is None:
            return self._send_json(500, {"error": "Store feedback non inizializzato."})

        query, limit, offset = self._parse_paging(parsed)
        pretty = (query.get("pretty", ["0"])[0] or "").lower() in {"1", "true", "yes"}

        items = self.feedback_store.list_items()
        items.sort(key=lambda x: (x.get("server_received_at") or x.get("created_at") or ""), reverse=True)
        total = len(items)
        if offset > 0:
            items = items[offset:]
        if limit > 0:
            items = items[:limit]

        return self._send_json(
            200,
            {
                "items": items,
                "total": total,
                "offset": offset,
                "limit": limit,
                "server_time": now_iso(),
            },
            pretty=pretty,
        )

    def _handle_feedback_post(self):
        if self.feedback_store is None:
            return self._send_json(500, {"error": "Store feedback non inizializzato."})
        try:
            payload = self._read_json_body()
            safe = sanitize_feedback(payload)
            total = self.feedback_store.append_item(safe)
            linked_case = None
            if self.case_store is not None and safe.get("case_id"):
                linked_case = self.case_store.mark_feedback(safe["case_id"], safe.get("server_received_at"))

            return self._send_json(
                201,
                {
                    "ok": True,
                    "server_id": safe["server_id"],
                    "total": total,
                    "linked_case": clean_text(linked_case.get("case_id"), 120) if isinstance(linked_case, dict) else "",
                    "server_time": now_iso(),
                },
            )
        except ValueError as exc:
            return self._send_json(400, {"error": str(exc)})
        except Exception as exc:
            return self._send_internal_error("Salvataggio feedback", exc)

    def _handle_patients_get(self, parsed):
        if self.patient_store is None:
            return self._send_json(500, {"error": "Store pazienti non inizializzato."})
        query, limit, offset = self._parse_paging(parsed)
        pretty = (query.get("pretty", ["0"])[0] or "").lower() in {"1", "true", "yes"}
        items = self.patient_store.list_items()
        total = len(items)
        if offset > 0:
            items = items[offset:]
        if limit > 0:
            items = items[:limit]
        return self._send_json(
            200,
            {"items": items, "total": total, "offset": offset, "limit": limit, "server_time": now_iso()},
            pretty=pretty,
        )

    def _handle_patients_post(self):
        if self.patient_store is None:
            return self._send_json(500, {"error": "Store pazienti non inizializzato."})
        try:
            payload = self._read_json_body()
            safe = sanitize_patient(payload)
            item, total = self.patient_store.upsert_patient(safe)
            return self._send_json(201, {"ok": True, "item": item, "total": total, "server_time": now_iso()})
        except ValueError as exc:
            return self._send_json(400, {"error": str(exc)})
        except Exception as exc:
            return self._send_internal_error("Salvataggio paziente", exc)

    def _handle_cases_get(self, parsed):
        if self.case_store is None:
            return self._send_json(500, {"error": "Store casi non inizializzato."})
        query, limit, offset = self._parse_paging(parsed)
        pretty = (query.get("pretty", ["0"])[0] or "").lower() in {"1", "true", "yes"}
        patient_id = clean_text(query.get("patient_id", [""])[0], 80)
        items = self.case_store.list_items(patient_id=patient_id)
        total = len(items)
        if offset > 0:
            items = items[offset:]
        if limit > 0:
            items = items[:limit]
        return self._send_json(
            200,
            {
                "items": items,
                "total": total,
                "offset": offset,
                "limit": limit,
                "patient_id": patient_id,
                "server_time": now_iso(),
            },
            pretty=pretty,
        )

    def _handle_cases_due_get(self, parsed):
        if self.case_store is None:
            return self._send_json(500, {"error": "Store casi non inizializzato."})
        query, limit, _offset = self._parse_paging(parsed, default_limit=DUE_PAGE_LIMIT)
        pretty = (query.get("pretty", ["0"])[0] or "").lower() in {"1", "true", "yes"}
        patient_id = clean_text(query.get("patient_id", [""])[0], 80)
        items = self.case_store.list_due_items(patient_id=patient_id, limit=limit)
        return self._send_json(
            200,
            {
                "items": items,
                "total": len(items),
                "limit": limit,
                "patient_id": patient_id,
                "server_time": now_iso(),
            },
            pretty=pretty,
        )

    def _handle_cases_post(self):
        if self.case_store is None:
            return self._send_json(500, {"error": "Store casi non inizializzato."})
        try:
            payload = self._read_json_body()
            safe = sanitize_case(payload)
            item, total = self.case_store.upsert_case(safe)
            return self._send_json(201, {"ok": True, "item": item, "total": total, "server_time": now_iso()})
        except ValueError as exc:
            return self._send_json(400, {"error": str(exc)})
        except Exception as exc:
            return self._send_internal_error("Salvataggio caso", exc)

    def _handle_closures_get(self, parsed):
        if self.closure_store is None:
            return self._send_json(500, {"error": "Store chiusure non inizializzato."})
        query, limit, offset = self._parse_paging(parsed)
        pretty = (query.get("pretty", ["0"])[0] or "").lower() in {"1", "true", "yes"}
        items = self.closure_store.list_items()
        items.sort(key=lambda x: (x.get("server_received_at") or ""), reverse=True)
        total = len(items)
        if offset > 0:
            items = items[offset:]
        if limit > 0:
            items = items[:limit]
        return self._send_json(
            200,
            {"items": items, "total": total, "offset": offset, "limit": limit, "server_time": now_iso()},
            pretty=pretty,
        )

    def _handle_closures_post(self):
        if self.closure_store is None:
            return self._send_json(500, {"error": "Store chiusure non inizializzato."})
        try:
            payload = self._read_json_body()
            safe = sanitize_closure(payload)
            total = self.closure_store.append_item(safe)
            return self._send_json(201, {"ok": True, "closure_id": safe["closure_id"], "total": total, "server_time": now_iso()})
        except ValueError as exc:
            return self._send_json(400, {"error": str(exc)})
        except Exception as exc:
            return self._send_internal_error("Salvataggio chiusura", exc)


class BoundedThreadingHTTPServer(ThreadingHTTPServer):
    """ThreadingHTTPServer con tetto ai thread concorrenti: oltre il limite
    le nuove connessioni restano in coda nel backlog del socket."""

    daemon_threads = True
    max_concurrent_requests = 64

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._request_slots = threading.BoundedSemaphore(self.max_concurrent_requests)

    def process_request(self, request, client_address):
        self._request_slots.acquire()
        try:
            super().process_request(request, client_address)
        except Exception:
            self._request_slots.release()
            raise

    def process_request_thread(self, request, client_address):
        # eseguito nel thread worker: rilascia lo slot a richiesta conclusa
        try:
            super().process_request_thread(request, client_address)
        finally:
            self._request_slots.release()


def run_server(
    root: Path,
    host: str,
    port: int,
    feedback_file: Path,
    max_feedback: int,
    patients_file: Path,
    max_patients: int,
    cases_file: Path,
    max_cases: int,
    closures_file: Path,
    max_closures: int,
):
    host = require_loopback_host(host)
    VetWebHandler.feedback_store = FeedbackStore(feedback_file, max_records=max_feedback)
    VetWebHandler.patient_store = PatientStore(patients_file, max_records=max_patients)
    VetWebHandler.case_store = CaseStore(cases_file, max_records=max_cases)
    VetWebHandler.closure_store = ClosureStore(closures_file, max_records=max_closures)

    handler_factory = partial(VetWebHandler, directory=str(root.resolve()))
    httpd = BoundedThreadingHTTPServer((host, port), handler_factory)

    print(f"[OK] Server web attivo su http://{host}:{port}/web/")
    print(f"[OK] API feedback: http://{host}:{port}/api/triage-feedback")
    print(f"[OK] API pazienti: http://{host}:{port}/api/patients")
    print(f"[OK] API casi triage: http://{host}:{port}/api/patient-cases")
    print(f"[OK] API reminder due: http://{host}:{port}/api/patient-cases/due")
    print(f"[OK] API chiusure caso: http://{host}:{port}/api/case-closures")
    print(f"[OK] File feedback server: {feedback_file}")
    print(f"[OK] File pazienti server: {patients_file}")
    print(f"[OK] File casi server: {cases_file}")
    print(f"[OK] File chiusure server: {closures_file}")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
        print("[INFO] Server terminato.")


def main():
    parser = argparse.ArgumentParser(description="Server locale web + API feedback/pazienti/casi.")
    parser.add_argument("--root", default=os.environ.get("VETWEB_ROOT") or ".", help="Directory root da servire")
    parser.add_argument(
        "--host",
        default=os.environ.get("VETWEB_HOST") or "localhost",
        help="Host locale (localhost o IPv4 loopback; altri binding rifiutati)",
    )
    parser.add_argument("--port", type=int, default=int(os.environ.get("VETWEB_PORT") or "8000"), help="Porta")
    parser.add_argument("--feedback-file", default=os.environ.get("VETWEB_FEEDBACK_FILE") or "triage_feedback_server.json")
    parser.add_argument("--max-feedback", type=int, default=int(os.environ.get("VETWEB_MAX_FEEDBACK") or "5000"))
    parser.add_argument("--patients-file", default=os.environ.get("VETWEB_PATIENTS_FILE") or "triage_patients_server.json")
    parser.add_argument("--max-patients", type=int, default=int(os.environ.get("VETWEB_MAX_PATIENTS") or "10000"))
    parser.add_argument("--cases-file", default=os.environ.get("VETWEB_CASES_FILE") or "triage_cases_server.json")
    parser.add_argument("--max-cases", type=int, default=int(os.environ.get("VETWEB_MAX_CASES") or "20000"))
    parser.add_argument("--closures-file", default=os.environ.get("VETWEB_CLOSURES_FILE") or "triage_case_closures_server.json")
    parser.add_argument("--max-closures", type=int, default=int(os.environ.get("VETWEB_MAX_CLOSURES") or "50000"))
    args = parser.parse_args()

    root = Path(args.root).resolve()

    feedback_file = Path(args.feedback_file)
    if not feedback_file.is_absolute():
        feedback_file = (root / feedback_file).resolve()

    patients_file = Path(args.patients_file)
    if not patients_file.is_absolute():
        patients_file = (root / patients_file).resolve()

    cases_file = Path(args.cases_file)
    if not cases_file.is_absolute():
        cases_file = (root / cases_file).resolve()

    closures_file = Path(args.closures_file)
    if not closures_file.is_absolute():
        closures_file = (root / closures_file).resolve()

    run_server(
        root=root,
        host=args.host,
        port=int(args.port),
        feedback_file=feedback_file,
        max_feedback=int(args.max_feedback),
        patients_file=patients_file,
        max_patients=int(args.max_patients),
        cases_file=cases_file,
        max_cases=int(args.max_cases),
        closures_file=closures_file,
        max_closures=int(args.max_closures),
    )


if __name__ == "__main__":
    main()
