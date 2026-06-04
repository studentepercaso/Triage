#!/usr/bin/env python3
"""
Fix 5: Fonde i duplicati IT/EN nel web JSON.
Per ogni gruppo di duplicati, tiene la voce con più sezioni e
aggiunge le sezioni mancanti dalle altre.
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
    print(f"[{datetime.now():%H:%M:%S}] Fix duplicati...")

    with open(WEB_JSON, "r", encoding="utf-8") as f:
        db = json.load(f)
    voci = db["voci"]

    # Group by nome_originale
    by_orig = {}
    for i, e in enumerate(voci):
        orig = norm(e.get("nome_originale", ""))
        if not orig or len(orig) < 5:
            continue
        by_orig.setdefault(orig, []).append(i)

    # Find dupes (same nome_originale, same nome)
    dupes = {}
    for orig, indices in by_orig.items():
        if len(indices) < 2:
            continue
        # Also check that names are actually the same (not just same original like "Fever" vs "Febbre Q")
        names = [norm(voci[i].get("nome", "")) for i in indices]
        # Group by similar name
        groups = {}
        for idx in indices:
            n = norm(voci[idx].get("nome", ""))
            matched = False
            for key in groups:
                if n == key or n.startswith(key) or key.startswith(n) or (len(n) > 10 and n[:10] == key[:10]):
                    groups[key].append(idx)
                    matched = True
                    break
            if not matched:
                groups[n] = [idx]

        for key, group in groups.items():
            if len(group) >= 2:
                dupes[orig + "|" + key] = group

    print(f"  Gruppi duplicati: {len(dupes)}")

    # Merge: keep entry with most sections, add missing sections from others
    to_remove = set()
    merged_count = 0

    for key, indices in dupes.items():
        entries = [(i, voci[i]) for i in indices]
        # Sort by number of sections descending
        entries.sort(key=lambda x: -len(x[1].get("sezioni", {})))

        primary_idx, primary = entries[0]
        primary_sez = primary.get("sezioni", {})
        primary_text = str(primary.get("testo_completo", "") or "")

        for other_idx, other in entries[1:]:
            other_sez = other.get("sezioni", {})
            # Merge sections from other into primary
            sections_added = 0
            for sk, sv in other_sez.items():
                sv_str = str(sv).strip()
                if not sv_str or sv_str in ("&", "N/D", "N/A", "-"):
                    continue
                if sk not in primary_sez:
                    primary_sez[sk] = sv
                    sections_added += 1
                elif len(sv_str) > len(str(primary_sez[sk]).strip()) * 1.5:
                    # Other has significantly more content for this section
                    primary_sez[sk] = sv
                    sections_added += 1

            if sections_added > 0:
                primary["sezioni"] = primary_sez
                # Rebuild testo_completo
                parts = []
                for sk2, sv2 in primary_sez.items():
                    parts.append(f"[{sk2}]\n{sv2}")
                primary["testo_completo"] = "\n\n".join(parts)
                merged_count += 1

            to_remove.add(other_idx)

    # Remove duplicates (in reverse order to preserve indices)
    if to_remove:
        print(f"  Voci da rimuovere: {len(to_remove)}")
        print(f"  Sezioni merged: {merged_count}")
        for idx in sorted(to_remove, reverse=True):
            nome = voci[idx].get("nome", "")[:50]
            print(f"    - [{idx}] {nome}")
            voci.pop(idx)

    db["voci"] = voci
    db["metadata"]["totale_voci"] = len(voci)
    db["metadata"]["duplicati_rimossi"] = len(to_remove)
    db["metadata"]["data_fix_duplicati"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")

    with open(WEB_JSON, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False)

    print(f"\nDone. Rimossi: {len(to_remove)}, Voci finali: {len(voci)}")


if __name__ == "__main__":
    run()
