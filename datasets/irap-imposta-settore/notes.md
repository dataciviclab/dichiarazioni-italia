# Note tecniche — irap_imposta_settore

## Fonte

MEF — Dipartimento delle Finanze, vista `DIRTOT1002` ("Base imponibile ed imposta totale — Sezione di attività"), portale `analisi_stat`.
URL annuale: `https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree={year}DIRTOT1002&export=3`.

## Grano e chiave

- 1 riga = sezione di attività × anno d'imposta (22 righe: 21 sezioni ATECO + "Attivita' non classificabile").
- Chiave naturale: `[anno, sezione_attivita]`. Verificata su 220 righe (10 anni): 0 duplicati, 0 NULL.

## Copertura

- Anno d'imposta 2014–2023 (10 annualità), da file MEF di presentazione 2015–2024.
- `anno` = anno d'imposta (`{year} - 1`).

## Qualità e caveat

- **Fonte malformata e riparata**: tre nomi di sezione contengono un `;` non quotato (sezioni 05, 07, 15), quindi quelle righe hanno una cella in più e i valori slittano di uno. La clean riconosce il codice in `column02` e ricompone nome e valori. Senza riparazione si perderebbero ~169 mld di base.
- **Break di serie 2014→2015**: stessa definizione della base di `irap_imposta_regione` (base 605,8 → 444,7 mld, −26,6%). Leggere il trend dal 2015.
- **Cambio di perimetro a.i. 2022**: esonero IRAP delle persone fisiche (L. 234/2021, art. 1 comma 8); i contribuenti calano del 37% concentrandosi in agricoltura, sanità, commercio, trasporto e attività professionali. Base e imposta non calano.
- **Perimetro**: le 22 righe sono sezioni ATECO (la 22 è "Attivita' non classificabile", categoria della fonte); il totale coincide con `irap_imposta_regione`. La sezione P.A. qui non coincide con `irap_imposta_pa_regione` (perimetri diversi).
- **Valori**: raw in migliaia di euro, clean in euro (×1000); `***` → `NULL`; `TOTALE` escluso.

## Mart

- `mart_settori_anno` — sezione × anno (per-anno): base, imposta, aliquota effettiva, quota, rank.
- `mart_imposta_anno` — nazionale per anno (multi-year).

## Riferimenti

Verifiche e aliquote per settore: `README.md`.
