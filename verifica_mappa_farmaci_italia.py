#!/usr/bin/env python3
"""
Verifica e mappa farmaci/principi attivi del database rispetto ai medicinali
veterinari commercializzati in Italia.

Flusso:
1) Estrae candidati farmaco dalle sezioni terapeutiche del DB.
2) Verifica match diretto con open data Ministero Salute (medicinali veterinari).
3) Per nomi esteri prova risoluzione principio attivo via RxNorm.
4) Produce:
   - JSON dettagliato
   - report Markdown con sostituzioni proposte
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


DEFAULT_SECTIONS = [
    "FARMACI_SCELTA",
    "FARMACI_ALTERNATIVI",
    "FARMACI",
    "POSSIBILI_INTERAZIONI",
    "TRATTAMENTO",
]

STOPWORDS = {
    "cani",
    "cane",
    "gatti",
    "gatto",
    "farmaci",
    "terapia",
    "trattamento",
    "trattare",
    "considerare",
    "monitorare",
    "supporto",
    "nessuno",
    "nessun",
    "continua",
    "seguito",
    "dose",
    "dosi",
    "ridurre",
    "usare",
    "utilizzare",
    "ambulatorio",
    "ricoverato",
    "analgesici",
    "antibiotici",
    "antimicrobici",
    "predisposizione",
    "autore",
    "ringraziamenti",
    "varie",
    "lettura",
    "continua",
}

ACRONYMS_TO_IGNORE = {
    "ssri",
    "tca",
    "maoi",
    "fans",
    "ddavp",
    "gnrh",
    "ecg",
    "iop",
    "ace",
    "ibd",
    "cdv",
    "rbc",
    "act",
    "aptt",
    "ui",
    "iv",
    "im",
    "sc",
    "po",
}

DRUG_SUFFIXES = (
    "cillina",
    "cillin",
    "mycin",
    "micina",
    "cycline",
    "ciclina",
    "floxacin",
    "floxacina",
    "oxacina",
    "azole",
    "azolo",
    "zepam",
    "profen",
    "oxicam",
    "olone",
    "asone",
    "pril",
    "sartan",
    "dipine",
    "parin",
    "barbital",
    "prazole",
    "tidine",
    "mab",
    "nib",
    "caine",
    "curio",
    "gliflozin",
    "glitazone",
)

SALT_WORDS = {
    "sodio",
    "potassio",
    "triidrato",
    "tri idrato",
    "monoidrato",
    "idrato",
    "solfato",
    "cloridrato",
    "fosfato",
    "acetato",
    "meglumina",
    "maleato",
    "embonato",
    "besilato",
    "tartrato",
    "nitrato",
    "proprionato",
    "fumarato",
    "citrato",
    "benzoato",
}

BIOLOGICAL_KEYWORDS = {
    "virus",
    "batterio",
    "batteri",
    "ceppo",
    "sierotipo",
    "anatossina",
    "tossoide",
    "inattivato",
    "vivo",
    "antigene",
    "immunoglobulina",
}

# Sinonimi utili quando RxNorm restituisce una forma non direttamente presente
# nel dataset italiano veterinario.
RXNORM_INGREDIENT_SYNONYMS = {
    "amoxicillin": ["amoxicillina"],
    "clavulanate": ["acido clavulanico", "clavulanato"],
    "clavulanic acid": ["acido clavulanico", "clavulanato"],
    "ceftiofur sodium": ["ceftiofur"],
    "cyclosporine": ["ciclosporina"],
    "cyclosporine modified": ["ciclosporina"],
    "methylprednisolone acetate": ["metilprednisolone"],
    "methylprednisolone": ["metilprednisolone"],
    "diltiazem hydrochloride": ["diltiazem"],
    "fluticasone propionate": ["fluticasone", "fluticasone propionato"],
    "fluticasone furoate": ["fluticasone"],
    "toceranib phosphate": ["toceranib"],
    "apixaban": ["apixaban"],
}


def normalize(text: str) -> str:
    if not text:
        return ""
    text = text.lower().replace("’", "'").replace("`", "'")
    text = "".join(
        ch for ch in unicodedata.normalize("NFKD", text) if not unicodedata.combining(ch)
    )
    text = text.replace("alpha", "a")
    text = re.sub(r"[\u00ae\u2122]", "", text)
    text = re.sub(r"[^a-z0-9+/\- ]+", " ", text)
    text = re.sub(r"\s+", " ", text).strip(" -_/")
    return text


def clean_display(text: str) -> str:
    text = re.sub(r"[\u00ae\u2122]", "", text or "")
    text = " ".join(text.split())
    return text.strip(" .,:;()-")


def normalize_ingredient_core(raw_name: str) -> str:
    name = normalize(raw_name)
    if not name:
        return ""
    for salt in sorted(SALT_WORDS, key=len, reverse=True):
        name = re.sub(rf"\b{re.escape(salt)}\b", " ", name)
    name = re.sub(r"\b(acido)\b", "acido", name)
    name = re.sub(r"\s+", " ", name).strip()
    return name


def ingredient_variants(raw_name: str) -> set[str]:
    raw_norm = normalize(raw_name)
    core_norm = normalize_ingredient_core(raw_name)
    variants = {v for v in (raw_norm, core_norm) if v}
    if raw_norm.startswith("acido "):
        variants.add(raw_norm.replace("acido ", "", 1))
    if core_norm.startswith("acido "):
        variants.add(core_norm.replace("acido ", "", 1))
    return {v for v in variants if v}


def parse_principio_attivo_field(raw: str) -> list[str]:
    if not raw or raw == "-":
        return []
    parts: list[str] = []
    for chunk in raw.split("|"):
        left = chunk.split(" - ", 1)[0].strip()
        if not left or left == "-":
            continue
        for bit in re.split(r"\s*[+/;]\s*|\s*,\s*", left):
            bit = bit.strip()
            if not bit:
                continue
            norm_bit = normalize(bit)
            if not norm_bit:
                continue
            if any(k in norm_bit for k in BIOLOGICAL_KEYWORDS):
                continue
            parts.append(bit)
    return parts


class ItalyVetIndex:
    def __init__(self) -> None:
        self.active_variant_to_core: dict[str, set[str]] = defaultdict(set)
        self.core_to_display: dict[str, set[str]] = defaultdict(set)
        self.core_to_meds: dict[str, set[str]] = defaultdict(set)
        self.med_to_cores: dict[str, set[str]] = defaultdict(set)
        self.med_norm_to_display: dict[str, set[str]] = defaultdict(set)
        self.atc_en_to_core: dict[str, set[str]] = defaultdict(set)

    @property
    def active_variants(self) -> set[str]:
        return set(self.active_variant_to_core.keys())

    @property
    def med_variants(self) -> set[str]:
        return set(self.med_norm_to_display.keys())


def build_italy_index(path: Path) -> ItalyVetIndex:
    with path.open("r", encoding="utf-8") as f:
        rows = json.load(f)

    idx = ItalyVetIndex()
    for row in rows:
        med_name = clean_display(str(row.get("medicinale_veterinario") or ""))
        med_norm = normalize(med_name)
        if med_norm:
            idx.med_norm_to_display[med_norm].add(med_name)

        atc_vet = str(row.get("atc_vet") or "").strip()
        atc_en_norm = ""
        if "-" in atc_vet:
            atc_en_norm = normalize(atc_vet.split("-", 1)[1])

        ingredients = parse_principio_attivo_field(str(row.get("principio_attivo") or ""))
        row_core_set: set[str] = set()
        for ing in ingredients:
            core = normalize_ingredient_core(ing)
            if not core:
                continue
            row_core_set.add(core)
            idx.core_to_display[core].add(ing)
            if med_name:
                idx.core_to_meds[core].add(med_name)
            for variant in ingredient_variants(ing):
                idx.active_variant_to_core[variant].add(core)

        if atc_en_norm and row_core_set:
            for core in row_core_set:
                idx.atc_en_to_core[atc_en_norm].add(core)

        if med_name and row_core_set:
            idx.med_to_cores[med_name].update(row_core_set)

    return idx


def is_likely_brand(token: str) -> bool:
    token = clean_display(token)
    if not token:
        return False
    if re.search(r"\d", token):
        return False
    words = token.split()
    if len(words) > 3:
        return False
    token_norm = normalize(token)
    if token_norm in ACRONYMS_TO_IGNORE or token_norm in STOPWORDS:
        return False
    if re.search(r"\b(mg|kg|ml|ui|iu|iv|im|po|sc|ev|q[0-9])\b", token_norm):
        return False
    has_upper = any(ch.isupper() for ch in token)
    has_lower = any(ch.islower() for ch in token)
    if has_upper and has_lower:
        return True
    return False


def is_likely_drug_term(token: str, idx: ItalyVetIndex) -> bool:
    token = clean_display(token)
    token_norm = normalize(token)
    if not token_norm:
        return False
    if token_norm in STOPWORDS or token_norm in ACRONYMS_TO_IGNORE:
        return False
    if token_norm in idx.active_variants or token_norm in idx.atc_en_to_core or token_norm in idx.med_variants:
        return True
    if is_likely_brand(token):
        return True
    if len(token_norm) <= 3:
        return False
    if len(token_norm.split()) > 4:
        return False
    for part in re.split(r"\s*/\s*|\s*\+\s*|\s*,\s*|\s+e\s+|\s+o\s+", token_norm):
        part = part.strip()
        if not part:
            continue
        if part in STOPWORDS:
            continue
        if any(part.endswith(suf) for suf in DRUG_SUFFIXES):
            return True
    return False


def split_candidate_phrase(phrase: str) -> list[str]:
    phrase = clean_display(phrase)
    phrase = re.sub(
        r"^(ad es\.?|ad esempio|es\.?|per i|per le|per il|farmaci? di scelta|farmaci?)\s+",
        "",
        phrase,
        flags=re.IGNORECASE,
    ).strip()
    if not phrase:
        return []

    raw_parts = re.split(r"\s*;\s*|\s*,\s*|\s+oppure\s+|\s+o\s+", phrase)
    out: list[str] = []
    for raw in raw_parts:
        for part in re.split(r"\s*/\s*|\s*\+\s*", raw):
            part = clean_display(part)
            if part:
                out.append(part)
    return out


def iter_db_sections(db: dict[str, Any], wanted_sections: set[str]) -> tuple[str, str, str]:
    if "voci" in db:
        for voce in db.get("voci", []):
            name = str(voce.get("nome") or voce.get("name") or "")
            sezioni = voce.get("sezioni") or {}
            if not isinstance(sezioni, dict):
                continue
            for section, text in sezioni.items():
                if section in wanted_sections and isinstance(text, str):
                    yield name, section, text
    elif "entries" in db:
        for entry in db.get("entries", []):
            name = str(entry.get("name") or entry.get("nome") or "")
            sections = entry.get("sections") or {}
            if not isinstance(sections, dict):
                continue
            for section, text in sections.items():
                if section in wanted_sections and isinstance(text, str):
                    yield name, section, text


def extract_candidates(db: dict[str, Any], wanted_sections: set[str], idx: ItalyVetIndex) -> list[dict[str, Any]]:
    by_norm: dict[str, dict[str, Any]] = {}

    dose_pat = re.compile(r"([A-Za-zÀ-ÿ][A-Za-zÀ-ÿ0-9/ +\-]{2,80})\(([^)]{0,100})\)")
    ad_es_pat = re.compile(
        r"(?:ad es\.?|ad esempio|es\.?)\s*([A-Za-zÀ-ÿ0-9/ +,\-]{3,120})",
        re.IGNORECASE,
    )
    paren_pat = re.compile(r"\(([^)]{2,40})\)")
    comma_list_pat = re.compile(
        r"\b([A-Za-z][A-Za-z\-]{3,}(?:\s*,\s*[A-Za-z][A-Za-z\-]{3,}){1,6})\b"
    )

    def add_candidate(term: str, source: str, section: str, entry_name: str, excerpt: str) -> None:
        term = clean_display(term)
        term_norm = normalize(term)
        if not term_norm:
            return
        if len(term_norm) < 3:
            return
        if term_norm in STOPWORDS:
            return
        obj = by_norm.setdefault(
            term_norm,
            {
                "term": term,
                "term_norm": term_norm,
                "frequency": 0,
                "sections": set(),
                "sources": set(),
                "entries": set(),
                "examples": [],
            },
        )
        obj["frequency"] += 1
        obj["sections"].add(section)
        obj["sources"].add(source)
        if entry_name:
            obj["entries"].add(entry_name)
        if excerpt and len(obj["examples"]) < 2:
            obj["examples"].append(excerpt[:220].replace("\n", " "))

    for entry_name, section, text in iter_db_sections(db, wanted_sections):
        for m in dose_pat.finditer(text):
            left = clean_display(m.group(1))
            inside = normalize(m.group(2))
            if not re.search(r"\b(mg|mcg|ug|g|ui|iu|iv|im|po|sc|ev|q[0-9]|ogni)\b", inside):
                continue
            for term in split_candidate_phrase(left):
                add_candidate(term, "dose_context", section, entry_name, left)

        for m in ad_es_pat.finditer(text):
            right = clean_display(m.group(1))
            right = re.split(r"[.:\n]", right, maxsplit=1)[0]
            for term in split_candidate_phrase(right):
                add_candidate(term, "example_context", section, entry_name, right)

        for m in paren_pat.finditer(text):
            inner = clean_display(m.group(1))
            if is_likely_brand(inner):
                add_candidate(inner, "paren_brand", section, entry_name, inner)

        for m in comma_list_pat.finditer(text):
            phrase = clean_display(m.group(1))
            parts = [clean_display(p) for p in phrase.split(",")]
            if 2 <= len(parts) <= 6:
                for part in parts:
                    if part:
                        add_candidate(part, "comma_list", section, entry_name, phrase)

    out = []
    for cand in by_norm.values():
        likely = is_likely_drug_term(cand["term"], idx)
        if not likely and "paren_brand" not in cand["sources"]:
            continue
        cand["sections"] = sorted(cand["sections"])
        cand["sources"] = sorted(cand["sources"])
        cand["entries"] = sorted(cand["entries"])
        out.append(cand)

    out.sort(key=lambda x: (-x["frequency"], x["term_norm"]))
    return out


def resolve_direct(term_norm: str, idx: ItalyVetIndex) -> dict[str, Any]:
    matched_cores: set[str] = set()
    matched_meds: set[str] = set()
    match_types: set[str] = set()

    def apply_part(part: str) -> None:
        p = part.strip()
        if not p:
            return
        if p in idx.active_variant_to_core:
            matched_cores.update(idx.active_variant_to_core[p])
            match_types.add("principio_attivo")
        if p in idx.atc_en_to_core:
            matched_cores.update(idx.atc_en_to_core[p])
            match_types.add("atc_inglese")
        if p in idx.med_norm_to_display:
            matched_meds.update(idx.med_norm_to_display[p])
            match_types.add("medicinale_veterinario")

    apply_part(term_norm)
    for part in re.split(r"\s*/\s*|\s*\+\s*|\s+e\s+|\s+o\s+|\s*,\s*", term_norm):
        apply_part(part)

    if matched_cores:
        for core in matched_cores:
            matched_meds.update(idx.core_to_meds.get(core, set()))

    return {
        "matched_cores": matched_cores,
        "matched_meds": matched_meds,
        "match_types": match_types,
    }


def rxnorm_get_json(url: str, timeout: float = 15.0) -> dict[str, Any]:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; LibroFarmaciMapper/1.0)"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def rxnorm_lookup(term: str, cache: dict[str, Any]) -> dict[str, Any]:
    key = normalize(term)
    if not key:
        return {"rxcui": None, "ingredients": [], "error": None}
    if key in cache:
        return cache[key]

    out: dict[str, Any] = {"rxcui": None, "ingredients": [], "error": None}
    try:
        q = urllib.parse.quote(term)
        base = f"https://rxnav.nlm.nih.gov/REST/rxcui.json?name={q}&search=2"
        payload = rxnorm_get_json(base)
        ids = ((payload.get("idGroup") or {}).get("rxnormId")) or []
        if not ids:
            cache[key] = out
            return out
        rxcui = str(ids[0])
        out["rxcui"] = rxcui

        rel_url = f"https://rxnav.nlm.nih.gov/REST/rxcui/{rxcui}/related.json?tty=IN+PIN"
        rel = rxnorm_get_json(rel_url)
        concepts = ((rel.get("relatedGroup") or {}).get("conceptGroup")) or []
        ing: set[str] = set()
        for group in concepts:
            for cp in group.get("conceptProperties", []) or []:
                name = clean_display(str(cp.get("name") or ""))
                if name:
                    ing.add(name)
        out["ingredients"] = sorted(ing)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError) as exc:
        out["error"] = str(exc)

    cache[key] = out
    return out


def map_rxnorm_ingredients_to_italy(ingredients: list[str], idx: ItalyVetIndex) -> set[str]:
    mapped: set[str] = set()
    for ing in ingredients:
        ing_norm = normalize(ing)
        variants = {ing_norm}
        variants.update(normalize(x) for x in RXNORM_INGREDIENT_SYNONYMS.get(ing_norm, []))
        for var in variants:
            if not var:
                continue
            mapped.update(idx.active_variant_to_core.get(var, set()))
            mapped.update(idx.atc_en_to_core.get(var, set()))
    return mapped


def find_substitute_meds(cores: set[str], idx: ItalyVetIndex, limit: int = 8) -> list[str]:
    if not cores:
        return []

    if len(cores) == 1:
        core = next(iter(cores))
        return sorted(idx.core_to_meds.get(core, set()))[:limit]

    strict = [
        med
        for med, med_cores in idx.med_to_cores.items()
        if cores.issubset(med_cores)
    ]
    if strict:
        return sorted(strict)[:limit]

    union_set: set[str] = set()
    for core in cores:
        union_set.update(idx.core_to_meds.get(core, set()))
    return sorted(union_set)[:limit]


def write_markdown_report(
    out_path: Path,
    rows: list[dict[str, Any]],
    summary: dict[str, Any],
    db_path: Path,
    it_data_path: Path,
) -> None:
    mapped = [r for r in rows if r["status"] == "mappato_da_nome_estero"]
    unavailable = [r for r in rows if r["status"] == "non_disponibile_vet_it"]
    direct = [r for r in rows if r["status"] == "disponibile_vet_it"]

    lines: list[str] = []
    lines.append("# REPORT MAPPING FARMACI ITALIA")
    lines.append("")
    lines.append(f"- Data analisi: {dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"- Database analizzato: `{db_path.name}`")
    lines.append(f"- Fonte Italia (medicinali veterinari): `{it_data_path.name}`")
    lines.append("")
    lines.append("## Sintesi")
    lines.append(f"- Candidati farmaco analizzati: **{summary['total_terms']}**")
    lines.append(f"- Disponibili in IT (match diretto): **{summary['direct_match']}**")
    lines.append(f"- Mappati da nome estero (RxNorm -> IT): **{summary['mapped_from_foreign']}**")
    lines.append(f"- Non disponibili nel dataset veterinario IT: **{summary['not_available']}**")
    lines.append(f"- Non verificabili automaticamente: **{summary['unresolved']}**")
    lines.append("")
    lines.append(
        "Nota: il report verifica disponibilita nel dataset ufficiale dei medicinali veterinari; "
        "non copre automaticamente eventuale uso off-label di farmaci umani."
    )
    lines.append("")

    lines.append("## Sostituzioni Proposte")
    lines.append("")
    lines.append("| Termine nel DB | Principio attivo IT | Esempi medicinali veterinari IT | Occorrenze |")
    lines.append("|---|---|---|---:|")
    if mapped:
        for r in mapped[:300]:
            principles = ", ".join(r.get("italy_principi", [])[:4]) or "-"
            meds = ", ".join(r.get("sostituzioni_medicinali_it", [])[:4]) or "-"
            lines.append(f"| {r['term']} | {principles} | {meds} | {r['frequency']} |")
    else:
        lines.append("| - | - | - | - |")
    lines.append("")

    lines.append("## Non Disponibili Nel Dataset Veterinario IT")
    lines.append("")
    lines.append("| Termine nel DB | Principi trovati (RxNorm) | Occorrenze |")
    lines.append("|---|---|---:|")
    if unavailable:
        for r in unavailable[:300]:
            rx = ", ".join(r.get("rxnorm_ingredients", [])[:4]) or "-"
            lines.append(f"| {r['term']} | {rx} | {r['frequency']} |")
    else:
        lines.append("| - | - | - |")
    lines.append("")

    lines.append("## Match Diretti Piu Frequenti")
    lines.append("")
    lines.append("| Termine nel DB | Match | Occorrenze |")
    lines.append("|---|---|---:|")
    for r in direct[:80]:
        match = ", ".join(r.get("match_types", [])) or "-"
        lines.append(f"| {r['term']} | {match} | {r['frequency']} |")

    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Verifica e mappa farmaci del DB rispetto ai medicinali veterinari in Italia."
    )
    parser.add_argument(
        "--db",
        default="veterinary_database_tradotto_pulito_rimappato_aggiornato_v5_inline.json",
        help="Database JSON da analizzare.",
    )
    parser.add_argument(
        "--it-data",
        default="medicinali_veterinari_it.json",
        help="Open data JSON medicinali veterinari Italia.",
    )
    parser.add_argument(
        "--out-json",
        default="mappatura_farmaci_italia.json",
        help="Output JSON dettagliato.",
    )
    parser.add_argument(
        "--out-md",
        default="REPORT_MAPPING_FARMACI_ITALIA.md",
        help="Output report Markdown.",
    )
    parser.add_argument(
        "--rxnorm-cache",
        default=".cache_rxnorm_farmaci.json",
        help="Cache locale chiamate RxNorm.",
    )
    parser.add_argument(
        "--sections",
        nargs="*",
        default=DEFAULT_SECTIONS,
        help="Sezioni terapeutiche da analizzare.",
    )
    parser.add_argument(
        "--max-rxnorm-lookups",
        type=int,
        default=300,
        help="Massimo numero di lookup RxNorm in questa esecuzione.",
    )
    parser.add_argument(
        "--min-frequency",
        type=int,
        default=1,
        help="Frequenza minima del termine nel DB.",
    )
    parser.add_argument(
        "--include-unresolved",
        action="store_true",
        help="Include anche i termini non verificati automaticamente negli output.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    db_path = Path(args.db)
    it_data_path = Path(args.it_data)
    out_json_path = Path(args.out_json)
    out_md_path = Path(args.out_md)
    rx_cache_path = Path(args.rxnorm_cache)

    if not db_path.exists():
        raise SystemExit(f"File DB non trovato: {db_path}")
    if not it_data_path.exists():
        raise SystemExit(f"File open data Italia non trovato: {it_data_path}")

    idx = build_italy_index(it_data_path)

    with db_path.open("r", encoding="utf-8") as f:
        db = json.load(f)

    candidates = extract_candidates(db, set(args.sections), idx)
    candidates = [c for c in candidates if c["frequency"] >= args.min_frequency]

    if rx_cache_path.exists():
        try:
            rx_cache = json.loads(rx_cache_path.read_text(encoding="utf-8"))
            if not isinstance(rx_cache, dict):
                rx_cache = {}
        except json.JSONDecodeError:
            rx_cache = {}
    else:
        rx_cache = {}

    all_rows: list[dict[str, Any]] = []
    rows: list[dict[str, Any]] = []
    rx_lookups_done = 0

    for cand in candidates:
        term = cand["term"]
        term_norm = cand["term_norm"]
        direct = resolve_direct(term_norm, idx)

        row = {
            "term": term,
            "term_norm": term_norm,
            "frequency": cand["frequency"],
            "sections": cand["sections"],
            "sources": cand["sources"],
            "entries_count": len(cand["entries"]),
            "example": cand["examples"][0] if cand["examples"] else "",
            "status": "",
            "match_types": sorted(direct["match_types"]),
            "italy_principi": sorted(
                {
                    disp
                    for core in direct["matched_cores"]
                    for disp in idx.core_to_display.get(core, set())
                }
            )[:8],
            "sostituzioni_medicinali_it": sorted(direct["matched_meds"])[:8],
            "rxnorm_rxcui": None,
            "rxnorm_ingredients": [],
        }

        if direct["matched_cores"] or direct["matched_meds"]:
            row["status"] = "disponibile_vet_it"
            all_rows.append(row)
            rows.append(row)
            continue

        do_rxnorm = (
            rx_lookups_done < args.max_rxnorm_lookups
            and ("paren_brand" in cand["sources"] or is_likely_drug_term(term, idx))
        )
        if do_rxnorm:
            rx = rxnorm_lookup(term, rx_cache)
            rx_lookups_done += 1
            row["rxnorm_rxcui"] = rx.get("rxcui")
            row["rxnorm_ingredients"] = rx.get("ingredients") or []
            mapped_cores = map_rxnorm_ingredients_to_italy(row["rxnorm_ingredients"], idx)
            if mapped_cores:
                row["status"] = "mappato_da_nome_estero"
                row["italy_principi"] = sorted(
                    {
                        disp
                        for core in mapped_cores
                        for disp in idx.core_to_display.get(core, set())
                    }
                )[:8]
                row["sostituzioni_medicinali_it"] = find_substitute_meds(mapped_cores, idx, limit=8)
            else:
                if row["rxnorm_ingredients"]:
                    row["status"] = "non_disponibile_vet_it"
                else:
                    row["status"] = "non_verificato"
        else:
            row["status"] = "non_verificato"

        all_rows.append(row)
        if args.include_unresolved or row["status"] != "non_verificato":
            rows.append(row)

    rx_cache_path.write_text(json.dumps(rx_cache, ensure_ascii=False, indent=2), encoding="utf-8")

    status_count = Counter(r["status"] for r in all_rows)
    summary = {
        "total_terms": len(all_rows),
        "direct_match": status_count.get("disponibile_vet_it", 0),
        "mapped_from_foreign": status_count.get("mappato_da_nome_estero", 0),
        "not_available": status_count.get("non_disponibile_vet_it", 0),
        "unresolved": status_count.get("non_verificato", 0),
        "rxnorm_lookups_done": rx_lookups_done,
        "rows_written": len(rows),
    }

    payload = {
        "metadata": {
            "generated_at": dt.datetime.now().isoformat(timespec="seconds"),
            "source_db": str(db_path),
            "source_it_data": str(it_data_path),
            "sections": args.sections,
            "rxnorm_cache": str(rx_cache_path),
        },
        "summary": summary,
        "rows": sorted(
            rows,
            key=lambda r: (
                {"mappato_da_nome_estero": 0, "non_disponibile_vet_it": 1, "disponibile_vet_it": 2}.get(
                    r["status"], 3
                ),
                -int(r["frequency"]),
                r["term_norm"],
            ),
        ),
    }
    out_json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    write_markdown_report(out_md_path, payload["rows"], summary, db_path, it_data_path)

    print("Analisi completata.")
    print(f"- Candidati analizzati: {summary['total_terms']}")
    print(f"- Disponibili IT (diretti): {summary['direct_match']}")
    print(f"- Mappati da nome estero: {summary['mapped_from_foreign']}")
    print(f"- Non disponibili vet IT: {summary['not_available']}")
    print(f"- Non verificati: {summary['unresolved']}")
    print(f"- RxNorm lookup: {summary['rxnorm_lookups_done']}")
    print(f"- Output JSON: {out_json_path}")
    print(f"- Output MD: {out_md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
