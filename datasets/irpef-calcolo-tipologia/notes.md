# Note tecniche — irpef_calcolo_tipologia

## Fonte

MEF — Dipartimento delle Finanze, famiglia `AETIP*0201` ("Persone fisiche in base al reddito prevalente / Calcolo dell'Irpef / Regione"), portale `analisi_stat`.
Sei viste con schema identico: `AETIPLD0201` (dipendenti), `AETIPPE0201` (pensionati), `AETPFGA0201` (imprenditori), `AETPREA0201` (autonomi), `AETPRHA0201` (partecipanti s.d.p.), `AETIPRB0201` (proprietari fabbricati). La tipologia arriva da `inject_column` nel config.

## Grano e chiave

- 1 riga = regione × tipologia × anno d'imposta (21 regioni × 6 tipologie × 12 anni = 1.512 righe).
- Chiave naturale: `[anno, regione, cod_tipologia]`. Verificata: 0 duplicati, 0 NULL su anno/regione/tipologia.

## Copertura

- Anno d'imposta 2013–2024 (12 annualità), da file MEF di presentazione 2014–2025.
- La clean espone `anno = {year} - 1`; `cod_tipologia`/`tipologia` arrivano da `inject_column`.

## Qualità e caveat

- **Non è una partizione dell'IRPEF**: le sei tipologie coprono il 93,8% dei contribuenti e il 99,0% dell'imposta netta (a.i. 2023). Per il totale nazionale usare `irpef_imposta_tipologia`.
- **`TOTALE` doppio in tre viste**: `AETPFGA0201`, `AETPREA0201`, `AETPRHA0201` hanno due righe `TOTALE` (codice `0`, la seconda doppia). Il clean esclude per codice `0`.
- **`Non indicata`** esclusa come negli altri dataset regionali.
- **Lettura posizionale obbligatoria** (`header: false`, `skip: 9`, tutte `VARCHAR`): header instabile e numeri in formato italiano; `normalize_rows_to_columns` non è utilizzabile perché perde `inject_column`.
- **Anni pre-2013 esclusi**: file 2012–2013 con 17 colonne (manca `Codice`); 2010–2011 rispondono 200 con 0 byte.
- **Valori**: raw in migliaia di euro, clean in euro (×1000); `***` → `NULL`.

## Mart

- `mart_tipologie_anno` — tipologia × anno (multi-year): contribuenti, redditi, imposta lorda/detrazioni/netta, aliquote, incidenza detrazioni, quote, delta, rank.
- `mart_regioni_anno` — regione × anno × tipologia (per-anno).
- `mart_anno` — serie nazionale per anno d'imposta (multi-year): somma delle sei tipologie con contribuenti, redditi, imposta lorda/detrazioni/netta, aliquote e medie; `n_tipologie` deve restare 6. È il perimetro delle sei viste, **non** il totale IRPEF italiano: per quello usare `irpef_imposta_tipologia`.

## Riferimenti

Dettaglio: `README.md`.
