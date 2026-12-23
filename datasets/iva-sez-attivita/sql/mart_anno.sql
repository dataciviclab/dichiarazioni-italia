-- mart_anno.sql — iva_sez_attivita
-- Serie nazionale per anno d'imposta: totale delle sezioni ATECO per
-- contribuenti, volume d'affari, acquisti, valore aggiunto e imposte.
--
-- Caveat di fonte: la tassonomia ATECO passa da 22 sezioni (fino al 2023) a
-- 23 dall'a.i. 2024 (file di presentazione 2025): i codici cambiano significato
-- e slittano. Il totale nazionale è aggregato su tutte le sezioni; i confronti
-- per singola sezione a cavallo del 2024 richiedono una mappatura esplicita.
-- `n_sezioni` è esposto per rendere visibile il cambio di perimetro.
-- `quota_contribuenti_credito_pct` = contribuenti con imposta a credito /
-- contribuenti IVA totali (`contribuenti`), non `va_frequenza` (che conta
-- chi dichiara valore aggiunto).

SELECT
    anno,
    COUNT(DISTINCT sezione_attivita) AS n_sezioni,
    SUM(contribuenti) AS contribuenti,
    SUM(volume_frequenza) AS volume_frequenza,
    SUM(volume_affari_eur) AS volume_affari_eur,
    SUM(acquisti_frequenza) AS acquisti_frequenza,
    SUM(acquisti_eur) AS acquisti_eur,
    SUM(va_frequenza) AS va_frequenza,
    SUM(va_fiscale_eur) AS va_fiscale_eur,
    SUM(imposta_dovuta_frequenza) AS imposta_dovuta_frequenza,
    SUM(imposta_dovuta_eur) AS imposta_dovuta_eur,
    SUM(imposta_credito_frequenza) AS imposta_credito_frequenza,
    SUM(imposta_credito_eur) AS imposta_credito_eur,
    ROUND(SUM(va_fiscale_eur) / NULLIF(SUM(va_frequenza), 0), 0) AS va_per_dichiarante_eur,
    ROUND(
        100.0 * SUM(imposta_credito_frequenza) / NULLIF(SUM(contribuenti), 0),
        1
    ) AS quota_contribuenti_credito_pct
FROM clean_input
WHERE anno IS NOT NULL
GROUP BY anno
ORDER BY anno
