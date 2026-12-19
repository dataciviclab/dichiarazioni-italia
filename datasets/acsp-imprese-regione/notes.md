# Note tecniche — acsp_imprese_regione

## Fonte

MEF — Dipartimento delle Finanze, vista `ACSPIMP0201` ("Imprese — Regione"), portale `analisi_stat`.
URL annuale: `https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree={year}ACSPIMP0201&export=3`.

## Grano e chiave

- 1 riga = regione × anno d'imposta (21 regioni, Trentino in due P.A.).
- Chiave naturale: `[anno, regione]`. Verificata su 231 righe (11 anni): 0 duplicati, 0 NULL.
- `cod_regione` non è univoco: le due P.A. hanno codice `04`.

## Copertura

- Anno d'imposta 2014–2024 (11 annualità), da file MEF di presentazione 2015–2025 (21 righe per anno).
- Il file 2014 (a.i. 2013) ha layout diverso (73 celle, 3 colonne extra) ed è escluso.

## Qualità e caveat

- **Lettura posizionale**: `header: false`, `skip: 9`, delimitatore `;`, tutte le colonne `VARCHAR` (`source: config_only`). Serve perché i numeri sono in formato italiano e i file 2015–2025 hanno ordine colonne identico.
- **Non additività**: ogni voce è dichiarata su una riga diversa del modello; `totale_reddito` non è la somma delle voci di dettaglio.
- **Anomalia fonte a.i. 2017**: reddito contabilità semplificata in calo anomalo e perdite in aumento (issue #25); è nella riga `TOTALE` della fonte, non un artefatto della pipeline.
- **Blocchi duplicati**: `erogazioni_liberali`, `reddito_impresa` e `perdita_impresa` compaiono due volte e sono disambiguati come `*_blocco1`/`*_blocco2`. La corrispondenza blocco1=ordinaria / blocco2=semplificata è un'inferenza documentata, protetta dalla range rule `rapporto_blocco1_ordinaria: [0.97, 1.5]` su `mart_anno`.
- **Valori**: raw in migliaia di euro, clean in euro (×1000); `***` → `NULL`; colonne "Media" scartate; righe `TOTALE`/nota escluse.

## Mart

- `mart_regione_anno` — regione × anno (per-anno).
- `mart_anno` — nazionale per anno (multi-year), con determinazione del reddito d'impresa.

## Riferimenti

Metodologia e gerarchia famiglia ACSP: `README.md`.
