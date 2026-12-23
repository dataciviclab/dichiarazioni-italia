# Note tecniche — iva_sez_attivita

## Fonte

MEF — Dipartimento delle Finanze, vista `CIVATOT0202` ("IVA — Totale — Sezione di attività — Regione"), portale `analisi_stat`.
URL annuale: `https://www1.finanze.gov.it/finanze/analisi_stat/public/index.php?tree={year}CIVATOT0202&export=3`.

## Grano e chiave

- 1 riga = sezione di attività (ATECO) × anno d'imposta (22 sezioni fino al 2023, 23 dal 2024).
- Chiave naturale: `[anno, sezione_attivita]`. Verificata su 243 righe (11 anni): 0 duplicati, 0 NULL.

## Copertura

- Anno d'imposta 2014–2024 (11 annualità), da file MEF di presentazione 2015–2025.
- `anno` = anno d'imposta (`{year} - 1`).

## Qualità e caveat

- **Fonte malformata e riparata**: 2-3 nomi di sezione per anno contengono un `;` non quotato (sezioni 05, 07, 15), con una cella in più e valori slittati di uno. La clean riconosce il caso dalla posizione del codice e ricompone nome e valori; la somma delle sezioni coincide con la riga `TOTALE` (±0,00%). Fino al 2026-10-29 la riparazione mancava (perdita del 26-33% del volume nazionale in a.i. 2014–2023).
- **Non additività**: volume d'affari, acquisti e valore aggiunto sono grandezze distinte, non componenti di una somma.
- **Break di tassonomia a.i. 2024**: 22 sezioni fino al 2023, **23 dal 2024**. Cambiano sia i nomi sia i codici: es. `codice 16` = `Istruzione` (a.i. 2023) ma `Amministrazione pubblica e difesa; assicurazione sociale obbligatoria` (a.i. 2024), mentre `Istruzione e formazione` è il nuovo `codice 17`; il vecchio `10 Servizi di informazione e comunicazione` si sdoppia in `10` (`Attivita' editoriali, trasmissioni radiofoniche...`) e `11` (`Telecomunicazioni, programmazione e consulenza informatica...`), con i codici successivi che slittano di uno (`11` finanziarie → `12`, …, `22` non classificabile → `23`). Confronti anno-su-anno a cavallo del 2024 richiedono una mappatura semantica/ATECO esplicita, non il nome né il `codice`.
- **Righe escluse**: header, `TOTALE` (codice `0`), `Non indicata` e nota finale.
- **Schema 2014 diverso**: il file di presentazione 2015 (a.i. 2014) ha in più le coppie `Base imponibile` e `IVA di competenza` prima di `Imposta dovuta` e `Imposta a credito`. La clean usa la mappatura 18-23 per `{year} = 2015` e 12-17 dal 2016; prima il 2014 pubblicava 596,8 mld di imposta dovuta (in realtà Base imponibile) invece di 114,6 mld.
- **Valori**: raw in migliaia di euro, clean in euro (×1000); `***` → `NULL`; colonne "Media" scartate.

## Mart

- `mart_settori_anno` — sezione × anno (per-anno): contribuenti, volume, acquisti, valore aggiunto, imposte, quota, rank.
- `mart_anno` — serie nazionale per anno d'imposta (multi-year): totale di tutte le sezioni per contribuenti, volume, acquisti, valore aggiunto e imposte, con `n_sezioni` che rende visibile il passaggio 22→23 del 2024. `quota_contribuenti_credito_pct` è calcolata sui contribuenti totali (`imposta_credito_frequenza / contribuenti`), non su `va_frequenza`. Il totale nazionale è aggregato; i confronti per singola sezione a cavallo del 2024 richiedono una mappatura ATECO esplicita.

## Riferimenti

Verifiche e prime sezioni per volume: `README.md`.
