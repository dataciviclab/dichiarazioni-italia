-- mart_anno.sql — irpef_comunale
-- Serie nazionale per anno d'imposta, con lo stesso perimetro di mart_sintesi:
-- esclusi regione NULL, riga aggregata `codice_istat_comune = '0'`
-- (Mancante/errata) e comuni con contribuenti/imponibile non positivi.
--
-- `reddito_complessivo_eur` esiste nella fonte solo dall'a.i. 2023 (NULL prima):
-- non usarlo per una serie storica completa; le altre voci di reddito sono
-- disponibili su tutti gli anni.

SELECT
    anno_di_imposta AS anno,
    COUNT(DISTINCT codice_istat_comune) AS comuni,
    SUM(numero_contribuenti) AS contribuenti,
    SUM(reddito_imponibile_eur) AS reddito_imponibile_eur,
    SUM(imposta_netta_eur) AS imposta_netta_eur,
    SUM(addizionale_comunale_dovuta_eur) AS addizionale_comunale_eur,
    SUM(addizionale_regionale_dovuta_eur) AS addizionale_regionale_eur,
    ROUND(SUM(reddito_da_lavoro_dipendente_e_assimilati_eur), 0) AS reddito_lavoro_dipendente_eur,
    ROUND(SUM(reddito_da_pensione_eur), 0) AS reddito_pensione_eur,
    ROUND(SUM(reddito_da_fabbricati_eur), 0) AS reddito_fabbricati_eur,
    ROUND(SUM(reddito_da_partecipazione_eur), 0) AS reddito_partecipazione_eur,
    ROUND(
        SUM(reddito_da_lavoro_autonomo_comprensivo_valori_nulli_eur),
        0
    ) AS reddito_lavoro_autonomo_eur,
    ROUND(SUM(reddito_complessivo_eur), 0) AS reddito_complessivo_eur,
    ROUND(
        SUM(reddito_imponibile_eur) / NULLIF(SUM(numero_contribuenti), 0),
        0
    ) AS reddito_medio_per_contribuente_eur,
    ROUND(
        100.0 * SUM(imposta_netta_eur) / NULLIF(SUM(reddito_imponibile_eur), 0),
        2
    ) AS aliquota_effettiva_media_pct
FROM clean_input
WHERE regione IS NOT NULL
  AND codice_istat_comune <> '0'
  AND numero_contribuenti > 0
  AND reddito_imponibile_eur > 0
GROUP BY anno_di_imposta
ORDER BY anno
