#!/usr/bin/env python3
"""
Pulizia finale del DB:
1. Rimuovi voci "Test pagina X" senza nome reale
2. Rimuovi sezioni vuote (<5 car)
3. Tronca sezioni enormi (>10K car)
4. Pulisci nomi [EM] duplicati (es. "7 The Collapsed Patient" + "The Collapsed Patient")
5. Rimuovi voci con contenuto insignificante
"""
import json, re, unicodedata
from datetime import datetime

WEB_JSON = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"

def norm(s):
    t = str(s).lower()
    t = unicodedata.normalize('NFD', t)
    t = re.sub(r'[\u0300-\u036f]', '', t)
    t = re.sub(r'[^a-z0-9\s]', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()


def run():
    print(f"[{datetime.now():%H:%M:%S}] Pulizia finale...")

    with open(WEB_JSON, "r", encoding="utf-8") as f:
        db = json.load(f)
    voci = db["voci"]
    initial = len(voci)

    # ═══ 1. Rimuovi voci "Test pagina X" ═══
    remove_indices = set()
    for i, v in enumerate(voci):
        nome = v.get("nome", "")
        # "Test pagina 52" — no real name
        if re.match(r'^Test pagina \d+$', nome):
            remove_indices.add(i)

    print(f"1. Voci 'Test pagina X' da rimuovere: {len(remove_indices)}")

    # ═══ 2. Pulisci nomi [EM] duplicati ═══
    # Pattern: "[EM] 7 The Collapsed Patient" duplicate of "[EM] The Collapsed Patient"
    em_names = {}
    for i, v in enumerate(voci):
        nome = v.get("nome", "")
        if not nome.startswith("[EM] "):
            continue
        # Remove chapter number prefix: "[EM] 7 Title" → "[EM] Title"
        clean = re.sub(r'^\[EM\]\s*\d+\s+', '[EM] ', nome)
        clean_norm = norm(clean)
        if clean_norm in em_names:
            # Keep the one with more sections
            other_i = em_names[clean_norm]
            other_sez = len(voci[other_i].get("sezioni", {}))
            this_sez = len(v.get("sezioni", {}))
            if this_sez > other_sez:
                remove_indices.add(other_i)
                em_names[clean_norm] = i
            else:
                remove_indices.add(i)
        else:
            em_names[clean_norm] = i

    # Also fix remaining [EM] names: remove chapter number prefix
    for i, v in enumerate(voci):
        if i in remove_indices:
            continue
        nome = v.get("nome", "")
        if nome.startswith("[EM] "):
            clean = re.sub(r'^\[EM\]\s*\d+\s+', '[EM] ', nome)
            if clean != nome:
                v["nome"] = clean

    em_dupes = sum(1 for i in remove_indices if voci[i].get("nome", "").startswith("[EM]"))
    print(f"2. [EM] duplicati da rimuovere: {em_dupes}")

    # ═══ 3. Rimuovi voci con contenuto insignificante ═══
    for i, v in enumerate(voci):
        if i in remove_indices:
            continue
        sez = v.get("sezioni", {})
        real_sections = sum(1 for val in sez.values() if len(str(val).strip()) > 20)
        text_len = len(str(v.get("testo_completo", "") or ""))
        if real_sections == 0 and text_len < 100:
            remove_indices.add(i)

    print(f"3. Voci insignificanti totali da rimuovere: {len(remove_indices)}")

    # ═══ 4. Rimuovi sezioni vuote e tronca enormi ═══
    empty_removed = 0
    truncated = 0
    for v in voci:
        sez = v.get("sezioni", {})
        to_delete = []
        for k, val in sez.items():
            val_str = str(val).strip()
            if len(val_str) < 5:
                to_delete.append(k)
                empty_removed += 1
            elif len(val_str) > 10000:
                sez[k] = val_str[:10000] + "\n\n[...testo troncato per leggibilita...]"
                truncated += 1
        for k in to_delete:
            del sez[k]
        v["sezioni"] = sez

    print(f"4. Sezioni vuote rimosse: {empty_removed}")
    print(f"   Sezioni troncate (>10K): {truncated}")

    # ═══ 5. Standardizza nomi farmaci ═══
    for v in voci:
        nome = v.get("nome", "")
        if nome.startswith("Farmaco: "):
            # Capitalize properly
            ingredient = nome[9:]
            v["nome"] = f"Farmaco: {ingredient.strip().title()}"

    # ═══ 6. Rimuovi voci marcate ═══
    voci_clean = [v for i, v in enumerate(voci) if i not in remove_indices]
    print(f"\n5. Rimosse: {len(remove_indices)}, Rimaste: {len(voci_clean)}")

    # ═══ 7. Ricostruisci testo_completo per voci modificate ═══
    for v in voci_clean:
        sez = v.get("sezioni", {})
        if sez:
            parts = [f"[{k}]\n{val}" for k, val in sez.items()]
            v["testo_completo"] = "\n\n".join(parts)

    # ═══ 8. Statistiche finali ═══
    print(f"\n=== STATISTICHE FINALI ===")
    import collections
    tipi = collections.Counter(v.get("tipo_contenuto", "") for v in voci_clean)
    for t, c in tipi.most_common():
        print(f"  {t}: {c}")

    total_sections = sum(len(v.get("sezioni", {})) for v in voci_clean)
    empty_final = sum(1 for v in voci_clean
                      for val in v.get("sezioni", {}).values()
                      if len(str(val).strip()) < 5)
    print(f"  Sezioni totali: {total_sections}")
    print(f"  Sezioni vuote residue: {empty_final}")

    em_count = sum(1 for v in voci_clean if v.get("nome", "").startswith("[EM]"))
    print(f"  Voci [EM]: {em_count}")

    db["voci"] = voci_clean
    db["metadata"]["totale_voci"] = len(voci_clean)
    db["metadata"]["data_pulizia_finale"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")

    with open(WEB_JSON, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False)

    print(f"\nDB salvato: {len(voci_clean)} voci (da {initial})")


if __name__ == "__main__":
    run()
