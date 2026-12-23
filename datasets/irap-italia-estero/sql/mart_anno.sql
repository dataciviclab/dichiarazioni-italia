-- mart_anno.sql — irap_italia_estero
-- Serie nazionale per anno d'imposta: contribuenti, produzione netta e
-- ripartizione tra produzione realizzata in Italia e all'estero.
--
-- Caveat di fonte: dall'a.i. 2022 le persone fisiche sono esonerate dall'IRAP
-- (L. 234/2021, art. 1 comma 8). I contribuenti non sono confrontabili a
-- cavallo 2021/2022; produzione e valori economici sì, al netto delle persone
-- fisiche.

SELECT
    anno,
    SUM(contribuenti) AS contribuenti,
    SUM(prod_netta_freq) AS prod_netta_freq,
    SUM(prod_netta_eur) AS prod_netta_eur,
    SUM(vp_estero_freq) AS vp_estero_freq,
    SUM(vp_estero_eur) AS vp_estero_eur,
    SUM(vp_italia_freq) AS vp_italia_freq,
    SUM(vp_italia_eur) AS vp_italia_eur,
    ROUND(SUM(vp_estero_eur) * 100.0 / NULLIF(SUM(prod_netta_eur), 0), 2) AS quota_estero_pct,
    ROUND(SUM(vp_italia_eur) * 100.0 / NULLIF(SUM(prod_netta_eur), 0), 2) AS quota_italia_pct
FROM clean_input
WHERE anno IS NOT NULL
GROUP BY anno
ORDER BY anno
