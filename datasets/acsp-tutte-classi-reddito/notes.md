# Note tecniche — acsp_tutte_classi_reddito

## Fonte

MEF — Dipartimento delle Finanze, vista `ACSPGEN0202` ("Tutte le tipologie di contribuenti — Classi di reddito dichiarato in euro"), portale `analisi_stat`.
URL annuale: `https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree={year}ACSPGEN0202&export=3`.

## Grano e chiave

- 1 riga = classe di reddito × anno d'imposta (33 classi).
- Chiave naturale: `[anno, classe_reddito]`. Verificata su 396 righe (12 anni): 0 duplicati, 0 NULL.

## Copertura

- Anno d'imposta 2013–2024 (12 annualità), da file MEF di presentazione 2014–2025.
- Classi da "minore di -1.000" a "oltre 200.000" euro; soglie stabili dal 2014; `codice` `01`–`33`.

## Qualità e caveat

- **Lettura posizionale**: `header: false`, `skip: 9`, delimitatore `;`, tutte le colonne `VARCHAR` (`source: config_only`).
- **Non additività**: le colonne sono voci dichiarate su righe diverse del modello, non componenti di una somma. `reddito_continuita` è un sottoinsieme del totale, non un'alternativa.
- **Anomalia fonte a.i. 2017**: reddito di impresa in contabilità semplificata crolla e perdite aumentano (issue #25); il dato è nella fonte, va trattato come sospetto e non letto come trend.
- **Celle oscurate**: 49 righe su 396 (12,4%) hanno almeno una cella `NULL`.
- **Valori**: raw in migliaia di euro, clean in euro (×1000); `***` → `NULL`; colonne "Media" scartate; `TOTALE` e nota escluse.

## Mart

- `mart_classe_reddito_anno` — classe × anno (per-anno): società, reddito totale, reddito medio, quota, rank.
- `mart_anno` — nazionale per anno (multi-year).

## Riferimenti

Dettaglio e distribuzioni: `README.md`.
