"""Test semantici dei mart nazionali per anno (issue #72).

Ogni dataset dei 7 con gap nazionale espone `mart_anno`: serie annuale con
granularita' `anno` e misure aggregate dalle regioni/sezioni. Le fixture
verificano totali, denominatori e le esclusioni dichiarate nelle note.
"""

from __future__ import annotations

from pathlib import Path

import duckdb
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _run_mart(slug: str, fixture_sql: str) -> list[dict]:
    con = duckdb.connect()
    con.execute("CREATE TABLE clean_input AS " + fixture_sql)
    sql = (ROOT / "datasets" / slug / "sql" / "mart_anno.sql").read_text(encoding="utf-8")
    cur = con.execute(sql)
    columns = [d[0] for d in cur.description]
    return [dict(zip(columns, row)) for row in cur.fetchall()]


@pytest.mark.regression
def test_irap_italia_estero_mart_anno_totale_e_quote() -> None:
    rows = _run_mart(
        "irap-italia-estero",
        """
        SELECT * FROM (VALUES
            (2023, 'Lazio', 100, 10, 1000.0, 2, 100.0, 8, 900.0),
            ('2023', 'Lombardia', 300, 30, 3000.0, 4, 300.0, 26, 2700.0)
        ) AS t(anno, regione, contribuenti, prod_netta_freq, prod_netta_eur,
               vp_estero_freq, vp_estero_eur, vp_italia_freq, vp_italia_eur)
        """,
    )
    row = rows[0]
    assert row["anno"] == 2023
    assert row["contribuenti"] == 400
    assert row["prod_netta_eur"] == 4000.0
    assert row["vp_estero_eur"] == 400.0
    assert row["vp_italia_eur"] == 3600.0
    assert row["quota_estero_pct"] == 10.0
    assert row["quota_italia_pct"] == 90.0


@pytest.mark.regression
def test_irap_vp_regime_mart_anno_somma_regimi_e_deduzioni() -> None:
    rows = _run_mart(
        "irap-vp-regime",
        """
        SELECT * FROM (VALUES
            (2023, 'Lazio', 100, 1, 10.0, 1, 5.0, 1, 2.0, 1, 3.0, 1, 0.0, 1, 6.0, 1, 14.0),
            ('2023', 'Lombardia', 300, 1, 20.0, 0, NULL, 0, NULL, 0, NULL, 1, 5.0, 1, 10.0, 1, 15.0)
        ) AS t(anno, regione, contribuenti, vp_ord_freq, vp_ord_eur,
               vp_forf_freq, vp_forf_eur, vp_agr_freq, vp_agr_eur,
               vp_arti_freq, vp_arti_eur, vp_noncomm_freq, vp_noncomm_eur,
               deduzioni_freq, deduzioni_eur, prod_netta_freq, prod_netta_eur)
        """,
    )
    row = rows[0]
    assert row["contribuenti"] == 400
    assert row["vp_ord_eur"] == 30.0
    assert row["deduzioni_eur"] == 16.0
    assert row["prod_netta_eur"] == 29.0
    assert row["prod_netta_eur"] != row["vp_ord_eur"] + row["vp_forf_eur"]


@pytest.mark.regression
def test_ires_mart_anno_saldo_non_somma_redditi_e_perdite() -> None:
    rows = _run_mart(
        "ires-redditi-regione",
        """
        SELECT * FROM (VALUES
            (2023, 'Lazio', 10, 8, 100.0, 2, 20.0, 9, 120.0, 3, 30.0),
            ('2023', 'Lombardia', 20, 17, 250.0, 3, 40.0, 18, 300.0, 5, 50.0)
        ) AS t(anno, regione, n_dichiarazioni, reddito_continuita_freq,
               reddito_continuita_eur, perdita_continuita_freq,
               perdita_continuita_eur, reddito_totale_freq, reddito_totale_eur,
               perdita_totale_freq, perdita_totale_eur)
        """,
    )
    row = rows[0]
    assert row["n_dichiarazioni"] == 30
    assert row["reddito_totale_eur"] == 420.0
    assert row["perdita_totale_eur"] == 80.0
    assert row["saldo_reddito_eur"] == 340.0, "saldo = reddito - perdita"
    assert row["saldo_reddito_eur"] != row["reddito_totale_eur"] + row["perdita_totale_eur"]
    assert row["reddito_medio_dichiarazione_eur"] == 16.0


@pytest.mark.regression
def test_irpef_calcolo_tipologia_mart_anno_perimetro_sei_tipologie() -> None:
    righe = ", ".join(
        f"('2023', 'Lazio', '{cod}', '{nome}', 10, 1000.0, 1000.0, 300.0, 100.0, 200.0)"
        for cod, nome in [
            ("LD", "Dipendenti"),
            ("PE", "Pensionati"),
            ("IM", "Imprenditori"),
            ("AU", "Autonomi"),
            ("SP", "Soci"),
            ("PF", "Fabbricati"),
        ]
    )
    rows = _run_mart(
        "irpef-calcolo-tipologia",
        f"""
        SELECT * FROM (VALUES {righe}) AS t(anno, regione, cod_tipologia, tipologia,
            contribuenti, reddito_complessivo_eur, reddito_imponibile_eur,
            imposta_lorda_eur, detrazioni_eur, imposta_netta_eur)
        """,
    )
    row = rows[0]
    assert row["n_tipologie"] == 6
    assert row["contribuenti"] == 60
    assert row["reddito_imponibile_eur"] == 6000.0
    assert row["imposta_lorda_eur"] == 1800.0
    assert row["detrazioni_eur"] == 600.0
    assert row["imposta_netta_eur"] == 1200.0
    assert row["aliquota_lorda_pct"] == 30.0
    assert row["aliquota_netta_pct"] == 20.0
    assert row["incidenza_detrazioni_pct"] == 33.33


@pytest.mark.regression
def test_irpef_comunale_mart_anno_esclude_riga_codice_zero() -> None:
    rows = _run_mart(
        "irpef-comunale",
        """
        SELECT * FROM (VALUES
            (2024, '010001', 'Piemonte', 100, 1000.0, 200.0, 10.0, 5.0,
             600.0, 200.0, 50.0, 10.0, 140.0, 1000.0),
            (2024, '010002', 'Piemonte', 300, 3000.0, 600.0, 30.0, 15.0,
             1800.0, 600.0, 150.0, 30.0, 420.0, 3000.0),
            (2024, '0', 'Mancante/errata', 999, 9999.0, 999.0, 99.0, 99.0,
             999.0, 999.0, 999.0, 999.0, 999.0, 9999.0)
        ) AS t(anno_di_imposta, codice_istat_comune, regione, numero_contribuenti,
            reddito_imponibile_eur, imposta_netta_eur, addizionale_comunale_dovuta_eur,
            addizionale_regionale_dovuta_eur, reddito_da_lavoro_dipendente_e_assimilati_eur,
            reddito_da_pensione_eur, reddito_da_fabbricati_eur,
            reddito_da_partecipazione_eur,
            reddito_da_lavoro_autonomo_comprensivo_valori_nulli_eur,
            reddito_complessivo_eur)
        """,
    )
    row = rows[0]
    assert row["comuni"] == 2
    assert row["contribuenti"] == 400
    assert row["reddito_imponibile_eur"] == 4000.0
    assert row["imposta_netta_eur"] == 800.0
    assert row["addizionale_comunale_eur"] == 40.0
    assert row["reddito_lavoro_dipendente_eur"] == 2400.0
    assert row["reddito_medio_per_contribuente_eur"] == 10.0
    assert row["aliquota_effettiva_media_pct"] == 20.0


@pytest.mark.regression
def test_iva_mart_anno_totali_e_derivate() -> None:
    rows = _run_mart(
        "iva-sez-attivita",
        """
        SELECT * FROM (VALUES
            (2024, 'A', 10, 10, 1000.0, 5, 400.0, 8, 600.0, 6, 100.0, 2, 10.0),
            (2024, 'B', 20, 20, 2000.0, 10, 800.0, 12, 1200.0, 14, 300.0, 4, 30.0)
        ) AS t(anno, sezione_attivita, contribuenti, volume_frequenza,
            volume_affari_eur, acquisti_frequenza, acquisti_eur,
            va_frequenza, va_fiscale_eur, imposta_dovuta_frequenza,
            imposta_dovuta_eur, imposta_credito_frequenza, imposta_credito_eur)
        """,
    )
    row = rows[0]
    assert row["n_sezioni"] == 2
    assert row["contribuenti"] == 30
    assert row["volume_affari_eur"] == 3000.0
    assert row["va_fiscale_eur"] == 1800.0
    assert row["imposta_dovuta_eur"] == 400.0
    assert row["imposta_credito_eur"] == 40.0
    assert row["va_per_dichiarante_eur"] == 90.0
    assert row["quota_contribuenti_credito_pct"] == 20.0


@pytest.mark.regression
def test_mef_irpef_regionale_mart_anno_bande_nazionali() -> None:
    rows = _run_mart(
        "mef-irpef-regionale",
        """
        SELECT * FROM (VALUES
            (2023, 'Lazio', 'minore di -1.000', 10),
            (2023, 'Lazio', 'da 4.000 a 5.000', 20),
            (2023, 'Lazio', 'da 10.000 a 12.000', 30),
            ('2023', 'Lombardia', 'zero', 5),
            ('2023', 'Lombardia', 'da 7.500 a 10.000', 15),
            ('2023', 'Lombardia', 'oltre 300.000', 25)
        ) AS t(anno, regione, classe_reddito, numero_contribuenti)
        """,
    )
    row = rows[0]
    assert row["totale_contribuenti"] == 105.0
    assert row["contribuenti_fascia_inferiore"] == 15.0
    assert row["contribuenti_fascia_media"] == 35.0
    assert row["contribuenti_fascia_superiore"] == 55.0
    assert row["pct_fascia_inferiore"] == pytest.approx(14.29, abs=0.01)
    assert row["pct_fascia_media"] == pytest.approx(33.33, abs=0.01)
    assert row["pct_fascia_superiore"] == pytest.approx(52.38, abs=0.01)
    assert row["num_classi_presente"] == 6
    assert row["classi_non_mappate"] == 0
