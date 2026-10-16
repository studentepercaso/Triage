#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Primitive condivise per mapping bibliografici deterministici e fail-closed."""
import re
import unicodedata

WORD = re.compile(r"[^\W_]+", re.UNICODE)
SECTION_BLOCK = re.compile(
    r"(?ms)(^|\n\n)\[([^\]\n]+)\]\n.*?(?=\n\n\[[^\]\n]+\]\n|\Z)"
)
STOP = set(
    "della delle degli dei nel nei alla allo agli con per una uno che non come anche piu "
    "questo questa sono essere stato cane cani gatto gatti animale animali paziente pazienti".split()
)
MAPPING_SCOPE = "entry-level-bibliographic-topic-link-not-claim-evidence-or-veterinary-validation"
MAPPING_POLICY_KEYS = {
    "mapping_allowlist_entry_ids",
    "candidate_entry_ids",
    "allow_zero_mapping",
    "integration_status",
    "mapping_status",
    "mapping_scope",
}


def mapping_policy_declared(source):
    return isinstance(source, dict) and any(key in source for key in MAPPING_POLICY_KEYS)


def validate_unique_source_ids(sources, *, context="manifest"):
    """Rifiuta fonti senza ID o ID duplicati prima di qualunque integrazione."""
    if not isinstance(sources, list):
        raise ValueError(f"{context}: sources deve essere una lista")
    ids = []
    for index, source in enumerate(sources):
        if not isinstance(source, dict):
            raise ValueError(f"{context}: fonte #{index + 1} non valida")
        source_id = str(source.get("id") or "").strip()
        if not source_id:
            raise ValueError(f"{context}: fonte #{index + 1} senza id")
        ids.append(source_id)
    duplicates = sorted({source_id for source_id in ids if ids.count(source_id) > 1})
    if duplicates:
        raise ValueError(f"{context}: id fonte duplicati {duplicates}")
    return ids


def validate_mapping_policy(source, *, required_scope=MAPPING_SCOPE):
    """Valida la policy che autorizza la scrittura di link bibliografici web.

    La funzione non decide quali voci collegare: rende soltanto impossibili stati
    contraddittori o zero mapping impliciti. Restituisce l'allowlist normalizzata.
    """
    if not isinstance(source, dict):
        raise ValueError("fonte web non valida")
    source_id = str(source.get("id") or "<senza-id>").strip()
    if not (source.get("require_name_patterns_any") or source.get("require_name_prefixes_any")):
        raise ValueError(
            f"{source_id}: require_name_patterns_any o require_name_prefixes_any obbligatorio"
        )
    if not source.get("target_sections"):
        raise ValueError(f"{source_id}: target_sections obbligatorio")

    raw_allowlist = source.get("mapping_allowlist_entry_ids") or []
    if not isinstance(raw_allowlist, list):
        raise ValueError(f"{source_id}: mapping_allowlist_entry_ids deve essere una lista")
    allowlist = [str(value).strip() for value in raw_allowlist]
    if any(not value for value in allowlist):
        raise ValueError(f"{source_id}: mapping_allowlist_entry_ids contiene ID vuoti")
    if len(allowlist) != len(set(allowlist)):
        raise ValueError(f"{source_id}: mapping_allowlist_entry_ids duplicati")

    expected_integration = "integrated" if allowlist else "available-unmapped"
    if source.get("integration_status") != expected_integration:
        raise ValueError(
            f"{source_id}: integration_status={source.get('integration_status')!r}, "
            f"atteso {expected_integration!r}"
        )
    expected_mapping = (
        "linked-by-explicit-bibliographic-allowlist" if allowlist else "available-unmapped"
    )
    if source.get("mapping_status") != expected_mapping:
        raise ValueError(
            f"{source_id}: mapping_status={source.get('mapping_status')!r}, "
            f"atteso {expected_mapping!r}"
        )
    if source.get("mapping_scope") != required_scope:
        raise ValueError(f"{source_id}: mapping_scope non canonico")

    allow_zero = source.get("allow_zero_mapping")
    if not isinstance(allow_zero, bool):
        raise ValueError(f"{source_id}: allow_zero_mapping deve essere booleano")
    if allowlist and allow_zero:
        raise ValueError(f"{source_id}: allow_zero_mapping incompatibile con allowlist non vuota")
    if not allowlist and not allow_zero:
        raise ValueError(f"{source_id}: zero mapping non autorizzato esplicitamente")
    return allowlist


def normalize_text(value):
    value = unicodedata.normalize("NFKD", str(value or ""))
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", value.lower()).strip()


def word_tokens(value, *, min_len=1, drop_stopwords=False):
    tokens = [token for token in WORD.findall(normalize_text(value)) if len(token) >= min_len]
    if drop_stopwords:
        tokens = [token for token in tokens if token not in STOP]
    return tokens


def exact_pattern_match(text, pattern):
    """Match di parola/frase completa; non interpreta stem o prefissi impliciti."""
    text_norm = normalize_text(text)
    pattern_norm = normalize_text(pattern)
    if not pattern_norm:
        return False
    return re.search(
        rf"(?<![a-z0-9]){re.escape(pattern_norm)}(?![a-z0-9])",
        text_norm,
    ) is not None


def token_prefix_match(text, prefix):
    """Match esplicitamente prefissale su un singolo token."""
    prefix_norm = normalize_text(prefix)
    if not prefix_norm or " " in prefix_norm:
        return False
    return any(token.startswith(prefix_norm) for token in word_tokens(text))


def name_gate_ok(source, raw_name):
    """Gate nome condiviso: exact e prefix hanno campi e semantiche distinte."""
    required_exact = [str(x) for x in (source.get("require_name_patterns_any") or []) if str(x).strip()]
    required_prefix = [str(x) for x in (source.get("require_name_prefixes_any") or []) if str(x).strip()]
    excluded_exact = [str(x) for x in (source.get("exclude_name_patterns") or []) if str(x).strip()]
    excluded_prefix = [str(x) for x in (source.get("exclude_name_prefixes_any") or []) if str(x).strip()]
    title_prefixes = [str(x) for x in (source.get("title_prefixes") or []) if str(x).strip()]

    # Nessuna ancora esplicita equivale a nessuna autorizzazione al mapping.
    if not required_exact and not required_prefix:
        return False
    if not (
        any(exact_pattern_match(raw_name, pattern) for pattern in required_exact)
        or any(token_prefix_match(raw_name, prefix) for prefix in required_prefix)
    ):
        return False
    if any(exact_pattern_match(raw_name, pattern) for pattern in excluded_exact):
        return False
    if any(token_prefix_match(raw_name, prefix) for prefix in excluded_prefix):
        return False
    if title_prefixes and not any(token_prefix_match(raw_name, prefix) for prefix in title_prefixes):
        return False
    return True


def target_section_text(source, entry):
    targets = [str(x).strip() for x in (source.get("target_sections") or []) if str(x).strip()]
    if not targets:
        return ""
    sections = entry.get("sezioni") if isinstance(entry.get("sezioni"), dict) else {}
    chunks = [str(sections.get(section) or "").strip() for section in targets]
    return "\n".join(chunk for chunk in chunks if chunk)


def score_target_sections(source, entry):
    """Score informativo sulle sole sezioni dichiarate; il nome non contribuisce."""
    text = target_section_text(source, entry)
    score = 0.0
    matched = []
    for raw_term, raw_weight in (source.get("weighted_terms") or {}).items():
        if exact_pattern_match(text, raw_term):
            score += float(raw_weight)
            matched.append(str(raw_term))
    for raw_keyword in (source.get("keywords") or []):
        if " " in normalize_text(raw_keyword) and exact_pattern_match(text, raw_keyword):
            score += 5.0
            matched.append(str(raw_keyword))
    return score, matched[:6]


def remove_embedded_sections(text, section_names):
    """Rimuove tutte le copie delle sezioni indicate da testo_completo."""
    wanted = {normalize_text(name).upper() for name in section_names}

    def replacement(match):
        return "" if normalize_text(match.group(2)).upper() in wanted else match.group(0)

    cleaned = SECTION_BLOCK.sub(replacement, str(text or ""))
    return cleaned.strip()


def canonical_refs(refs):
    """Una sola ref per fonte_id, preservando ordine e contenuto della prima."""
    output = []
    seen = set()
    for ref in refs or []:
        if not isinstance(ref, dict):
            continue
        source_id = str(ref.get("fonte_id") or "").strip()
        if not source_id or source_id in seen:
            continue
        seen.add(source_id)
        output.append(ref)
    return output


def synchronize_entry_sources(entry, refs, rendered_section, section_name="FONTI_ESTERNE"):
    """Forma canonica: refs strutturate + sezione; nessuna copia in testo_completo."""
    refs = canonical_refs(refs)
    if refs:
        entry["fonti_esterne"] = refs
    else:
        entry.pop("fonti_esterne", None)

    sections = entry.get("sezioni") if isinstance(entry.get("sezioni"), dict) else {}
    if refs and rendered_section:
        sections[section_name] = str(rendered_section).strip()
    else:
        sections.pop(section_name, None)
    entry["sezioni"] = sections
    entry["testo_completo"] = remove_embedded_sections(entry.get("testo_completo"), {section_name})
    return refs
