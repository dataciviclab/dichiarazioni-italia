# Note tecniche — irap_italia_estero

## Fonte

MEF — Dipartimento delle Finanze, vista `DIRTOT030001` ("IRAP — Produzione realizzata in Italia e all'estero — Regione"), portale `analisi_stat`.
URL annuale: `https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree={year}DIRTOT030001&export=3`.

## Grano e chiave

- 1 riga = regione × anno d'imposta (21 regioni, Trentino in due P.A.).
- Chiave naturale: `[anno, regione]`. Verificata su 210 righe (10 anni): 0 duplicati, 0 NULL.

## Copertura

- Anno d'imposta 2014–2023 (10 annualità), da file MEF di presentazione 2015–2024.
- `anno` = anno d'imposta (`{year} - 1`).

## Qualità e caveat

- **Lettura posizionale**: `header: false`, `skip: 9`, tutte le colonne `VARCHAR` (`source: config_only`). `vp_estero_freq` con `source: auto` veniva tipizzata `DOUBLE` in 2 anni su 10 e corrotta dalla macro (40 celle ×10); fix #21.
- **Italia + estero ricompongono la produzione netta** (a.i. 2023: 517,2 + 9,2 = 526,4 mld, scarto di arrotondamento 0,001%).
- **Cambio di perimetro a.i. 2022**: esonero IRAP delle persone fisiche (L. 234/2021, art. 1 comma 8). Contribuenti non confrontabili a cavallo del 2021/2022; produzione e valori economici sì, al netto delle persone fisiche.
- **Valori**: raw in migliaia di euro, clean in euro (×1000); `***` → `NULL`; colonne "Media" scartate; header, `TOTALE`, `Non indicata` e nota finale escluse.

## Mart

- `mart_regioni_anno` — regione × anno (per-anno): contribuenti, produzione netta, quote Italia/estero, quota nazionale, rank.
- `mart_anno` — serie nazionale per anno d'imposta (multi-year): contribuenti, produzione netta e produzione realizzata in Italia/estero con quote. Somma le 21 regioni; restano i caveat di perimetro 2021/2022.

## Riferimenti

Dettaglio e quote regionali: `README.md`.
