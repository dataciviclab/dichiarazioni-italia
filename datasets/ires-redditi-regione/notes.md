# Note tecniche — ires_redditi_regione

## Fonte

MEF — Dipartimento delle Finanze, vista `BASCTOT020101` ("Società di capitali — Redditi d'impresa — Regione"), portale `analisi_stat`.
URL annuale: `https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree={year}BASCTOT020101&export=3`.

## Grano e chiave

- 1 riga = regione × anno d'imposta (21 regioni, Trentino in due P.A.).
- Chiave naturale: `[anno, regione]`. Verificata su 210 righe (10 anni): 0 duplicati, 0 NULL.

## Copertura

- Anno d'imposta 2014–2023 (10 annualità), da file MEF di presentazione 2015–2024.
- `anno` = anno d'imposta (`{year} - 1`).

## Qualità e caveat

- **Lettura posizionale**: `header: false`, `skip: 9`, tutte le colonne `VARCHAR` (`source: config_only`). `source: auto` tipizzava `DOUBLE` alcune frequenze e le macro le corrompevano: 112 celle sbagliate su 10 anni (es. Molise 3.220 → 322); fix #21.
- **Reddito e perdita non si sommano**: sono esiti alternativi della stessa dichiarazione; il saldo si legge come `reddito − perdita`.
- **Perimetro**: società di capitali (modello UNICO SC), lato opposto rispetto alle società di persone (`acsp_*`) e alle partite IVA (`abpf_*`).
- **Valori**: raw in migliaia di euro, clean in euro (×1000); `***` → `NULL`; colonne "Media" scartate; header, `TOTALE` e nota finale escluse.

## Mart

- `mart_regioni_anno` — regione × anno (per-anno): dichiarazioni, reddito e perdita (totale e in continuità), quota, rank.
- `mart_anno` — serie nazionale per anno d'imposta (multi-year): dichiarazioni, reddito e perdita (totale e in continuità), `saldo_reddito_eur` (reddito − perdita) e reddito medio per dichiarazione. Reddito e perdita restano esiti alternativi, non si sommano. `reddito_medio_dichiarazione_eur` ha denominatore `reddito_totale_freq` (dichiarazioni con reddito), non `n_dichiarazioni`: a.i. 2023 313.802 € su 917.104 dichiarazioni con reddito vs 208.007 € su 1.383.554 totali.

## Riferimenti

Dettaglio: `README.md`.
