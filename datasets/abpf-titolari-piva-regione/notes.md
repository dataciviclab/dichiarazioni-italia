# Note tecniche — abpf_titolari_piva_regione

## Fonte

MEF — Dipartimento delle Finanze, vista `ABPFTIT0201` ("Titolari di partita IVA — Regione"), portale `analisi_stat`.
URL annuale: `https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree={year}ABPFTIT0201&export=3`.

## Grano e chiave

- 1 riga = regione × anno d'imposta (21 regioni: Trentino diviso in P.A. Bolzano e P.A. Trento).
- Chiave naturale: `[anno, regione]`. Verificata su 210 righe (10 anni): 0 duplicati, 0 NULL.
- `cod_regione` non è univoco per regione: le due P.A. condividono il codice `04`.

## Copertura

- Anno d'imposta 2015–2024 (10 annualità), da file MEF di presentazione 2016–2025 (21 righe per anno).
- La clean espone l'anno d'imposta (`{year} - 1`), non l'anno di presentazione dell'URL.

## Qualità e caveat

- **Colonne per nome**: l'insieme delle colonne cambia tra gli anni (149 nomi nei file 2012–2013, 150 nel 2014–2018, 144 dal 2019) e l'ordine non è stabile. Si leggono le 144 colonne comuni alla finestra 2016–2025 con `header: true` + `all_varchar: true`.
- **Non additività**: le voci sono dichiarazioni distinte, non componenti di una somma. `reddito_netto_regime_forfetario` e `reddito_netto_regime_di_vantaggio` sono regimi alternativi, non vanno sommati al reddito complessivo.
- **Valori**: raw in migliaia di euro, clean in euro (×1000); `***` (riservatezza) → `NULL`; colonne "Media" scartate (si ricalcolano).
- **Righe escluse**: header, `TOTALE`, `Non indicata`, `(*) Comprensivo dei valori nulli` e nota finale.

## Mart

- `mart_regione_anno` — regione × anno (per-anno).
- `mart_anno` — nazionale per anno (multi-year).

## Riferimenti

Dettaglio schema e lettura per nome: `README.md`.
