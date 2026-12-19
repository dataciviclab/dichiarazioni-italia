# Note tecniche — acsp_tutte_regione

## Fonte

MEF — Dipartimento delle Finanze, vista `ACSPGEN0201` ("Tutte le tipologie di contribuenti — Regione"), portale `analisi_stat`.
URL annuale: `https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree={year}ACSPGEN0201&export=3`.

## Grano e chiave

- 1 riga = regione × anno d'imposta (21 regioni, Trentino in due P.A.).
- Chiave naturale: `[anno, regione]`. Verificata su 252 righe (12 anni): 0 duplicati, 0 NULL.
- `cod_regione` non è univoco: le due P.A. hanno codice `04`.

## Copertura

- Anno d'imposta 2013–2024 (12 annualità), da file MEF di presentazione 2014–2025 (21 righe per anno).
- È il totale della famiglia ACSP (società di persone), senza celle `NULL` in nessuna colonna.

## Qualità e caveat

- **Lettura posizionale**: `header: false`, `skip: 9`, delimitatore `;`, tutte le colonne `VARCHAR` (`source: config_only`).
- **Non additività**: le colonne sono voci dichiarate su righe diverse del modello, non componenti di una somma (`totale_reddito` ≠ somma delle voci di dettaglio). `reddito_continuita` è un sottoinsieme del totale.
- **Anomalia fonte a.i. 2017**: reddito di impresa in contabilità semplificata in calo anomalo e perdite in aumento (issue #25); è nei file grezzi, non un artefatto della pipeline.
- **Valori**: raw in migliaia di euro, clean in euro (×1000); `***` → `NULL`; colonne "Media" scartate; `TOTALE` e nota escluse.

## Mart

- `mart_regione_anno` — regione × anno (per-anno): società, totale reddito, reddito medio, quota, rank.
- `mart_anno` — nazionale per anno (multi-year).

## Riferimenti

Dettaglio: `README.md`.
