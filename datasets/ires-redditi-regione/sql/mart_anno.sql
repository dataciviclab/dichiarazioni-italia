-- mart_anno.sql — ires_redditi_regione
-- Serie nazionale per anno d'imposta: dichiarazioni, reddito e perdita
-- d'impresa delle società di capitali.
--
-- Reddito e perdita sono esiti alternativi della stessa dichiarazione: non
-- vanno sommati. `saldo_reddito_eur` è reddito totale meno perdita totale.
-- `reddito_medio_dichiarazione_eur` usa `reddito_totale_freq` (dichiarazioni
-- con reddito), non `n_dichiarazioni` totali: a.i. 2023 313.802 € su 917.104
-- dichiarazioni con reddito contro 208.007 € su 1.383.554 dichiarazioni totali.

SELECT
    anno,
    SUM(n_dichiarazioni) AS n_dichiarazioni,
    SUM(reddito_continuita_freq) AS reddito_continuita_freq,
    SUM(reddito_continuita_eur) AS reddito_continuita_eur,
    SUM(perdita_continuita_freq) AS perdita_continuita_freq,
    SUM(perdita_continuita_eur) AS perdita_continuita_eur,
    SUM(reddito_totale_freq) AS reddito_totale_freq,
    SUM(reddito_totale_eur) AS reddito_totale_eur,
    SUM(perdita_totale_freq) AS perdita_totale_freq,
    SUM(perdita_totale_eur) AS perdita_totale_eur,
    ROUND(SUM(reddito_totale_eur) - SUM(perdita_totale_eur), 0) AS saldo_reddito_eur,
    ROUND(
        SUM(reddito_totale_eur) / NULLIF(SUM(reddito_totale_freq), 0),
        0
    ) AS reddito_medio_dichiarazione_eur
FROM clean_input
WHERE anno IS NOT NULL
GROUP BY anno
ORDER BY anno
