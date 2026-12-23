# Note tecniche — irap_vp_regime

## Fonte

MEF — Dipartimento delle Finanze, vista `DIRTOT020001` ("IRAP — Valore della produzione per regime — Regione"), portale `analisi_stat`.
URL annuale: `https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree={year}DIRTOT020001&export=3`.

## Grano e chiave

- 1 riga = regione × anno d'imposta (21 regioni, Trentino in due P.A.).
- Chiave naturale: `[anno, regione]`. Verificata su 210 righe (10 anni): 0 duplicati, 0 NULL.

## Copertura

- Anno d'imposta 2014–2023 (10 annualità), da file MEF di presentazione 2015–2024.
- `anno` = anno d'imposta (`{year} - 1`).

## Qualità e caveat

- **Lettura posizionale**: l'header è corrotto in alcuni anni (nomi colonna che cambiano anche nell'encoding), quindi `header: false`, `skip: 9`, tutte le colonne `VARCHAR`, nomi propri in `clean.sql`.
- **Regimi = perimetro, non componenti da sommare alla produzione netta**: la somma dei cinque regimi è il valore della produzione; la netta si ottiene sottraendo le deduzioni (a.i. 2023: 1.016,1 − 489,6 = 526,4 mld).
- **Cambio di perimetro a.i. 2022**: esonero IRAP delle persone fisiche (L. 234/2021, art. 1 comma 8); la voce arti e professioni crolla (21,4 → 8,8 mld) e i contribuenti totali calano da 3,33 M a 2,10 M. Confronto 2021→2022 da fare al netto delle persone fisiche.
- **Break di definizione IRAP 2014→2015**: vale anche qui; leggere il trend dal 2015.
- **Valori**: raw in migliaia di euro, clean in euro (×1000); `***` → `NULL`; colonne "Media" scartate; header, `TOTALE` e nota escluse.

## Mart

- `mart_regioni_anno` — regione × anno (per-anno): produzione per regime, deduzioni, produzione netta, quota nazionale, rank.
- `mart_anno` — serie nazionale per anno d'imposta (multi-year): stessi regimi in colonne larghe, deduzioni, produzione netta e `incidenza_deduzioni_pct`. Restano il break 2014→2015 e il cambio di perimetro 2022.

## Riferimenti

Verifiche e dettaglio: `README.md`.
