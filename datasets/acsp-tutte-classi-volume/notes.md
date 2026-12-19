# Note tecniche — acsp_tutte_classi_volume

## Fonte

MEF — Dipartimento delle Finanze, vista `ACSPGEN0203` ("Tutte le tipologie di contribuenti — Classi di volume d'affari in euro"), portale `analisi_stat`.
URL annuale: `https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree={year}ACSPGEN0203&export=3`.

## Grano e chiave

- 1 riga = classe di volume d'affari × anno d'imposta (38 classi).
- Chiave naturale: `[anno, classe_volume_affari]`. Verificata su 456 righe (12 anni): 0 duplicati, 0 NULL.

## Copertura

- Anno d'imposta 2013–2024 (12 annualità), da file MEF di presentazione 2014–2025.
- Classi da "assenza dichiarazione IVA" (`codice = '00'`) a "oltre 250.000.000" euro (`codice` `00`–`37`).

## Qualità e caveat

- **Lettura posizionale**: `header: false`, `skip: 9`, delimitatore `;`, tutte le colonne `VARCHAR` (`source: config_only`).
- **Non additività**: le colonne sono voci dichiarate su righe diverse del modello, non componenti di una somma. `reddito_continuita` è un sottoinsieme del totale.
- **Prima classe**: `codice = '00'` significa assenza di dichiarazione IVA, non volume zero.
- **Anomalia fonte a.i. 2017**: stessa anomalia della famiglia ACSP (issue #25), non leggere il 2017 come trend.
- **Celle oscurate**: 73 righe su 456 (16,0%) hanno almeno una cella `NULL`; per questo i totali del taglio possono differire leggermente da `acsp_tutte_regione`.
- **Valori**: raw in migliaia di euro, clean in euro (×1000); `***` → `NULL`; colonne "Media" scartate; `TOTALE` e nota escluse.

## Mart

- `mart_classe_volume_affari_anno` — classe × anno (per-anno): società, reddito totale, reddito medio, quota, rank.
- `mart_anno` — nazionale per anno (multi-year).

## Riferimenti

Dettaglio: `README.md`.
