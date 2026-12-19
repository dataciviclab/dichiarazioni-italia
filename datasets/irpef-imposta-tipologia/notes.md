# Note tecniche — irpef_imposta_tipologia

## Fonte

MEF — Dipartimento delle Finanze, vista `AETPTOT0401` ("Persone fisiche totali — Confronto tra imposte nette"), portale `analisi_stat`.
URL annuale: `https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree={year}AETPTOT0401&export=3`.

## Grano e chiave

- 1 riga = tipologia di contribuente × anno d'imposta (202 righe su 13 anni).
- Chiave naturale: `[anno, tipologia]`. Verificata: 0 duplicati, 0 NULL.
- `tipologia` è canonica (derivata dal codice della fonte); il codice non è esposto perché cambia significato dal file 2019 (a.i. 2018).

## Copertura

- Anno d'imposta 2012–2024 (13 annualità), da file MEF di presentazione 2013–2025.
- Il file 2012 non ha la colonna `Codice` ed è escluso; a.i. 2011 resta fuori.

## Qualità e caveat

- **Encoding `cp1252` obbligatorio**: i file fino al 2019 (e il 2021) hanno un byte non UTF-8; con `utf-8` il reader fallisce o scarta la riga.
- **Additività**: le tipologie ricostruiscono il `TOTALE` della fonte in 12 anni su 13 (differenza 0 sui contribuenti, ≤2.000 € sull'imposta). Eccezione a.i. 2015: fonte oscura (`***`) l'imposta di "Redditi a tassazione sostitutiva" e del `TOTALE`.
- **`***`**: solo nel file 2016 (a.i. 2015), su 2 righe; nel clean diventa `NULL`.
- **Denominatore media**: `imposta_media_contribuente_eur` divide l'imposta netta per tutti i contribuenti della tipologia, non solo per quelli con imposta positiva.
- **Righe escluse**: header (letto come dato), `TOTALE` (codice `0`) e nota finale. Colonne "Media" scartate.
- **Valori**: raw in migliaia di euro, clean in euro (×1000).

## Mart

- `mart_tipologie_anno` — tipologia × anno (per-anno): contribuenti, imposta netta, media, quota, rank.
- `mart_anno` — nazionale per anno (multi-year): contribuenti, imposta netta, media, delta %.

## Riferimenti

Dettaglio: `README.md`.
