#!/usr/bin/env python3
"""
Converte PDF in JSON con lo stesso formato degli altri libri:
{metadata: {...}, pages: [{pageNumber, text}, ...]}
Divide in chunk da ~700KB per processabilità.
"""
import json, sys, os, math
from datetime import datetime

def convert_pdf(pdf_path, chunk_size_pages=150):
    import fitz  # PyMuPDF

    print(f"[{datetime.now():%H:%M:%S}] Apertura {os.path.basename(pdf_path)}...")
    doc = fitz.open(pdf_path)
    total_pages = len(doc)
    print(f"  Pagine: {total_pages}")

    metadata = {
        "title": doc.metadata.get("title", ""),
        "author": doc.metadata.get("author", ""),
        "subject": doc.metadata.get("subject", ""),
        "keywords": doc.metadata.get("keywords", ""),
        "creator": doc.metadata.get("creator", ""),
        "producer": doc.metadata.get("producer", ""),
        "creationDate": doc.metadata.get("creationDate", ""),
        "modificationDate": doc.metadata.get("modificationDate", ""),
        "totalPages": total_pages,
        "sourceFile": os.path.basename(pdf_path),
    }

    # Extract all pages
    pages = []
    for i in range(total_pages):
        page = doc[i]
        text = page.get_text("text")
        pages.append({
            "pageNumber": i + 1,
            "width": round(page.rect.width, 3),
            "height": round(page.rect.height, 3),
            "rotation": page.rotation,
            "text": text,
        })
        if (i + 1) % 100 == 0:
            print(f"  Estratte {i+1}/{total_pages} pagine...")

    doc.close()
    print(f"  Totale caratteri: {sum(len(p['text']) for p in pages):,}")

    # Save full JSON
    base = os.path.splitext(pdf_path)[0]
    full_json = base + ".json"
    with open(full_json, "w", encoding="utf-8") as f:
        json.dump({"metadata": metadata, "pages": pages}, f, ensure_ascii=False)
    print(f"  Salvato: {full_json} ({os.path.getsize(full_json)/1024/1024:.1f} MB)")

    # Split into chunks
    n_chunks = math.ceil(total_pages / chunk_size_pages)
    for c in range(n_chunks):
        start = c * chunk_size_pages
        end = min((c + 1) * chunk_size_pages, total_pages)
        chunk_pages = pages[start:end]
        chunk_fn = f"{base}_chunk_{c+1:03d}.json"
        with open(chunk_fn, "w", encoding="utf-8") as f:
            json.dump({"metadata": metadata, "pages": chunk_pages}, f, ensure_ascii=False)
        chars = sum(len(p["text"]) for p in chunk_pages)
        print(f"  Chunk {c+1}: pg {start+1}-{end} ({chars:,} car) → {chunk_fn}")

    return full_json, n_chunks


if __name__ == "__main__":
    pdfs = [
        "c:/Libro/Textbook of Small Animal Emergency Medicine.pdf",
        "c:/Libro/Small Animal Critical Care Medicine, 3rd Edition.pdf",
    ]
    for pdf in pdfs:
        if os.path.exists(pdf):
            convert_pdf(pdf)
            print()
        else:
            print(f"Non trovato: {pdf}")
