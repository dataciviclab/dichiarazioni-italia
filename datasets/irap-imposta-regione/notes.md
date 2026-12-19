# Note tecniche — irap_imposta_regione

## Fonte

MEF — Dipartimento delle Finanze, vista `DIRTOT1001` ("Base imponibile ed imposta totale — Regione"), portale `analisi_stat`.
URL annuale: `https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree={year}DIRTOT1001&export=3`.

## Grano e chiave

- 1 riga = regione × anno d'imposta (21 regioni, Trentino in due P.A.).
- Chiave naturale: `[anno, regione]`. Verificata su 210 righe (10 anni): 0 duplicati, 0 NULL.

## Copertura

- Anno d'imposta 2014–2023 (10 annualità), da file MEF di presentazione 2015–2024 (21 righe per anno).
- `anno` = anno d'imposta (`{year} - 1`).

## Qualità e caveat

- **Break di serie 2014→2015**: la base imponibile passa da 605,8 a 444,7 mld (−26,6%) e l'imposta da 30,03 a 23,29 mld (−22,4%), con schema identico: cambio di definizione/perimetro della base non documentato nella fonte. Leggere il trend dal 2015.
- **Cambio di perimetro a.i. 2022**: esonero IRAP delle persone fisiche (L. 234/2021, art. 1 comma 8). La voce "Persone fisiche" sparisce; contribuenti −37% apparente. Confronto omogeneo 2021→2022: contribuenti +0,8%, base +12,3%, imposta +11,2%. Contribuenti e medie non confrontabili a cavallo del 2021/2022.
- **Aliquota effettiva**: `imposta_eur / base_imponibile_eur`, non l'aliquota di legge.
- **Perimetro**: totale P.A. incluse; la scomposizione P.A. è in vista separata (`irap_imposta_pa_regione`). Totali = somma delle 21 regioni dichiarate; riga `TOTALE` e `Non indicata` escluse.
- **Valori**: raw in migliaia di euro, clean in euro (×1000); `***` → `NULL`; colonne "Media" scartate; header, `TOTALE`, nota escluse.

## Mart

- `mart_regioni_anno` — regione × anno (per-anno): base, imposta, aliquota effettiva, quota, rank.
- `mart_imposta_anno` — nazionale per anno (multi-year): base, imposta, aliquota, delta %.

## Riferimenti

Dettaglio verifiche: `README.md`.
