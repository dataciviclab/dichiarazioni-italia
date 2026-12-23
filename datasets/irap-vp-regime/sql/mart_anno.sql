-- mart_anno.sql — irap_vp_regime
-- Serie nazionale per anno d'imposta: contribuenti, valore della produzione
-- per regime, deduzioni e produzione netta.
--
-- Caveat di fonte:
-- - i cinque regimi sono il perimetro del valore della produzione (somma =
--   produzione lorda); la netta si ottiene sottraendo le deduzioni;
-- - break di definizione IRAP tra a.i. 2014 e 2015: leggere il trend dal 2015;
-- - dall'a.i. 2022 le persone fisiche sono esonerate dall'IRAP (L. 234/2021):
--   contribuenti e arti/professioni non sono confrontabili a cavallo 2021/2022.

SELECT
    anno,
    SUM(contribuenti) AS contribuenti,
    SUM(vp_ord_freq) AS vp_ord_freq,
    SUM(vp_ord_eur) AS vp_ord_eur,
    SUM(vp_forf_freq) AS vp_forf_freq,
    SUM(vp_forf_eur) AS vp_forf_eur,
    SUM(vp_agr_freq) AS vp_agr_freq,
    SUM(vp_agr_eur) AS vp_agr_eur,
    SUM(vp_arti_freq) AS vp_arti_freq,
    SUM(vp_arti_eur) AS vp_arti_eur,
    SUM(vp_noncomm_freq) AS vp_noncomm_freq,
    SUM(vp_noncomm_eur) AS vp_noncomm_eur,
    SUM(deduzioni_freq) AS deduzioni_freq,
    SUM(deduzioni_eur) AS deduzioni_eur,
    SUM(prod_netta_freq) AS prod_netta_freq,
    SUM(prod_netta_eur) AS prod_netta_eur,
    ROUND(
        100.0 * SUM(deduzioni_eur)
        / NULLIF(
            COALESCE(SUM(vp_ord_eur), 0)
            + COALESCE(SUM(vp_forf_eur), 0)
            + COALESCE(SUM(vp_agr_eur), 0)
            + COALESCE(SUM(vp_arti_eur), 0)
            + COALESCE(SUM(vp_noncomm_eur), 0),
            0
        ),
        2
    ) AS incidenza_deduzioni_pct
FROM clean_input
WHERE anno IS NOT NULL
GROUP BY anno
ORDER BY anno
