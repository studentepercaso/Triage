# Cleanup file workspace

- Data: `2026-03-13`
- Archivio creato: `archive_cleanup_20260313`
- Criterio: spostamento conservativo di file temporanei, report di debug, backup intermedi, log vecchi e report legacy

## Categorie archiviate

- `temp_debug`
  Include `tmp_*` e `temp_*`
  Totale spostati: `170`
- `reports_temp`
  Include `REPORT_TMP*`, `REPORT_TEMP*`, `TMP_REPORT*`, `TEMP_TEST_REPORT*`, `REPORT_TRIA*TEMP*`, `REPORT_TEST_TMP*`, `tmp_report_*`
  Totale spostati: `29`
- `backups_and_logs`
  Include `*.bak_*` e `*.log`
  Totale spostati: `20`
- `legacy_reports`
  Include report storici e file di check non piu operativi
  Totale spostati: `10`

## Stato finale

- Nessun file residuo con pattern `tmp_*`
- Nessun file residuo con pattern `temp_*`
- Nessun file residuo con pattern `REPORT_TMP*` / `REPORT_TEMP*`
- Nessun backup residuo `*.bak_*` nel root
- Nessun log residuo `*.log` nel root

## Tracciabilita

- Manifest completo: `archive_cleanup_20260313/MANIFEST_CLEANUP_20260313.txt`
