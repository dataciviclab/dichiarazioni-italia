-- mart_anno.sql — irpef_calcolo_tipologia
-- Serie nazionale per anno d'imposta: somma delle sei tipologie di contribuente
-- (viste AETIP*0201) per contribuenti, redditi, imposta lorda, detrazioni e
-- imposta netta, con aliquote effettive.
--
-- ⚠️ Perimetro dichiarato: è il totale delle sei tipologie, NON il totale
-- dell'IRPEF italiana. Le sei viste coprono il 93,8% dei contribuenti e il
-- 99,0% dell'imposta netta (a.i. 2023); per il totale nazionale usare
-- `irpef_imposta_tipologia`. `n_tipologie` deve restare 6.

SELECT
    anno,
    COUNT(DISTINCT cod_tipologia) AS n_tipologie,
    SUM(contribuenti) AS contribuenti,
    SUM(reddito_complessivo_eur) AS reddito_complessivo_eur,
    SUM(reddito_imponibile_eur) AS reddito_imponibile_eur,
    SUM(imposta_lorda_eur) AS imposta_lorda_eur,
    SUM(detrazioni_eur) AS detrazioni_eur,
    SUM(imposta_netta_eur) AS imposta_netta_eur,
    ROUND(
        100.0 * SUM(imposta_lorda_eur) / NULLIF(SUM(reddito_imponibile_eur), 0),
        2
    ) AS aliquota_lorda_pct,
    ROUND(
        100.0 * SUM(imposta_netta_eur) / NULLIF(SUM(reddito_imponibile_eur), 0),
        2
    ) AS aliquota_netta_pct,
    ROUND(
        100.0 * SUM(detrazioni_eur) / NULLIF(SUM(imposta_lorda_eur), 0),
        2
    ) AS incidenza_detrazioni_pct,
    ROUND(
        SUM(reddito_imponibile_eur) / NULLIF(SUM(contribuenti), 0),
        0
    ) AS reddito_imponibile_medio_eur,
    ROUND(
        SUM(imposta_netta_eur) / NULLIF(SUM(contribuenti), 0),
        0
    ) AS imposta_netta_media_eur
FROM clean_input
WHERE anno IS NOT NULL
GROUP BY anno
ORDER BY anno
