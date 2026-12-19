# Note tecniche — acsp_professionisti_regione

## Fonte

MEF — Dipartimento delle Finanze, vista `ACSPPROF0201` ("Professionisti — Regione"), portale `analisi_stat`.
URL annuale: `https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree={year}ACSPPROF0201&export=3`.

## Grano e chiave

- 1 riga = regione × anno d'imposta (21 regioni, Trentino in due P.A.).
- Chiave naturale: `[anno, regione]`. Verificata su 147 righe (7 anni): 0 duplicati, 0 NULL.

## Copertura

- Anno d'imposta 2018–2024 (7 annualità), da file MEF di presentazione 2019–2025 (21 righe per anno).
- La serie parte dal 2018: prima la fonte usa nomi/definizioni diversi per i compensi non annotati (studi di settore → ISA).

## Qualità e caveat

- **Lettura posizionale**: `header: false`, `skip: 9`, delimitatore `;`, tutte le colonne `VARCHAR` (`source: config_only`), per evitare lo sniffing dei numeri in formato italiano.
- **Non additività**: `compensi` e `totale_spese` sono flussi lordi, `totale_reddito` è il netto; le voci di spesa sono un sottoinsieme di `totale_spese`. Non sommarli.
- **Celle oscurate**: `reddito_partecipazione_associazione` è `NULL` nel 41% delle righe; `capitali_diversi` nel 26%.
- **Valori**: raw in migliaia di euro, clean in euro (×1000); `***` → `NULL`; colonne "Media" scartate; `TOTALE` e nota escluse.

## Mart

- `mart_regione_anno` — regione × anno (per-anno): compensi, spese, reddito, margine, quote e rank.
- `mart_anno` — nazionale per anno (multi-year).

## Riferimenti

Schema e note metodologiche: `README.md`.
