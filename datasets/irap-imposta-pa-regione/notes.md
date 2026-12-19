# Note tecniche — irap_imposta_pa_regione

## Fonte

MEF — Dipartimento delle Finanze, vista `DIRTOT0501` ("Base imponibile ed imposta relativa alle attività istituzionali esercitate dalle P.A. — Regione"), portale `analisi_stat`.
URL annuale: `https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree={year}DIRTOT0501&export=3`.

## Grano e chiave

- 1 riga = regione × anno d'imposta (21 regioni, Trentino in due P.A.).
- Chiave naturale: `[anno, regione]`. Verificata su 210 righe (10 anni): 0 duplicati, 0 NULL.

## Copertura

- Anno d'imposta 2014–2023 (10 annualità), da file MEF di presentazione 2015–2024 (21 righe per anno).
- `anno` = anno d'imposta (`{year} - 1`).

## Qualità e caveat

- **Perimetro**: solo attività istituzionali delle P.A.; complemento di `irap_imposta_regione` (vista totale). Le P.A. valgono il 35,3% dell'imposta IRAP (a.i. 2023).
- **`imposta_debito_eur`/`imposta_credito_eur`**: sono il saldo d'imposta dopo gli acconti, non una scomposizione di `imposta_netta_eur`.
- **`Numero contribuenti` non esposto**: nella fonte è il totale IRAP regionale; il conteggio P.A. è `base_imponibile_frequenza`.
- **Nessun break 2014→2015** per le P.A.; il perimetro P.A. non è toccato dall'esonero IRAP delle persone fisiche dal 2022 (L. 234/2021). Le serie P.A. restano confrontabili.
- **Righe escluse**: header (letto come dato), `TOTALE` (nel file 2015 mascherato `***`) e nota finale.
- **Valori**: raw in migliaia di euro, clean in euro (×1000); `***` → `NULL`; colonne "Media" scartate.

## Mart

- `mart_regioni_anno` — regione × anno (per-anno): base, imposta netta, saldo debito/credito, aliquota effettiva, quota, rank.
- `mart_imposta_anno` — nazionale per anno (multi-year): base, imposta, aliquota, delta %.

## Riferimenti

Metodologia e verifiche: `README.md`.
