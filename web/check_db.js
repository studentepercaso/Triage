const fs = require('fs');
const nodePath = require('path');
// Dataset canonico attivo (relativo alla cartella web/)
const path = nodePath.join(__dirname, '..', 'veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json');
const raw = fs.readFileSync(path, 'utf-8');
const db = JSON.parse(raw);
console.log('Chiavi principali:', Object.keys(db));

if (db.voci) {
    console.log('voci totali:', db.voci.length);
    // Show first 3 entry names
    db.voci.slice(0, 3).forEach((v, i) => console.log(`  voci[${i}] nome:`, v.nome || v.titolo || v.name || Object.keys(v).slice(0, 5)));
    // Count entries with a "segni_e_sintomi" or similar key
    const withSymptoms = db.voci.filter(v => v.segni_e_sintomi || v.segni_e_sintomi_anamnesi || v.sezioni);
    console.log('voci con segni_e_sintomi o sezioni:', withSymptoms.length);
} else {
    console.log('Nessuna chiave "voci" trovata');
}

if (db.entries) {
    console.log('entries count:', db.entries.length);
} else {
    console.log('Nessuna chiave "entries" trovata');
}

// Show metadata
if (db.versione) console.log('versione:', db.versione);
if (db.fonte) console.log('fonte:', db.fonte);
if (db.formato) console.log('formato:', db.formato);
if (db.data) console.log('data:', db.data);
if (db.note) console.log('note:', db.note);
