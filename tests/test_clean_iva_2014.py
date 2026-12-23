"""Regressione mappatura IVA 2014 vs 2015+ (issue #72).

Il raw di presentazione 2015 (a.i. 2014) ha in più le coppie
"Base imponibile"/"IVA di competenza": senza la mappatura dedicata il clean
leggeva la Base imponibile come imposta dovuta.
"""

from __future__ import annotations

from pathlib import Path

import duckdb
import pytest

ROOT = Path(__file__).resolve().parents[1]
CLEAN_SQL = ROOT / "datasets" / "iva-sez-attivita" / "sql" / "clean.sql"

MACROS = """
CREATE OR REPLACE MACRO normalize_string(val) AS NULLIF(TRIM(val::VARCHAR), '');
CREATE OR REPLACE MACRO normalize_italian_integer(val) AS
    TRY_CAST(REPLACE(TRIM(val::VARCHAR), '.', '') AS BIGINT);
CREATE OR REPLACE MACRO normalize_italian_number(val) AS
    TRY_CAST(REPLACE(REPLACE(TRIM(val::VARCHAR), '.', ''), ',', '.') AS DOUBLE);
"""


def _clean(year: int, rows: list[dict[int, str]]) -> list[dict]:
    con = duckdb.connect()
    con.execute(MACROS)
    cols = ", ".join(f"column{i:02d} VARCHAR" for i in range(41))
    con.execute(f"CREATE TABLE raw_input ({cols})")
    for row in rows:
        values = [row.get(i, "") for i in range(41)]
        con.execute(
            "INSERT INTO raw_input VALUES (" + ", ".join("?" for _ in range(41)) + ")",
            values,
        )
    sql = CLEAN_SQL.read_text(encoding="utf-8").replace("{year}", str(year))
    cur = con.execute(sql)
    columns = [d[0] for d in cur.description]
    return [dict(zip(columns, row)) for row in cur.fetchall()]


@pytest.mark.regression
def test_iva_clean_2014_mappa_imposta_dovuta_e_credito_dal_raw() -> None:
    rows = _clean(
        2015,
        [
            {
                0: "Agricoltura",
                1: "01",
                2: "100",
                3: "10",
                4: "1.000",
                6: "10",
                7: "500",
                9: "10",
                10: "500",
                # Colonne Base imponibile / IVA di competenza (decoy)
                12: "999",
                13: "9.999",
                15: "888",
                16: "8.888",
                # Imposta dovuta (18-20) e credito (21-23) nel 2014
                18: "11",
                19: "2.500",
                21: "22",
                22: "1.000",
            },
            {
                # Riga malformata: il ';' nel nome sposta tutto di una colonna
                0: "Fornitura di acqua",
                1: " reti fognarie",
                2: "05",
                3: "50",
                4: "5",
                5: "500",
                7: "5",
                8: "200",
                10: "5",
                11: "300",
                13: "999",
                14: "9.999",
                16: "888",
                17: "8.888",
                19: "7",
                20: "700",
                22: "8",
                23: "300",
            },
        ],
    )
    by_code = {r["codice"]: r for r in rows}
    normal = by_code["01"]
    assert normal["anno"] == 2014
    assert normal["imposta_dovuta_frequenza"] == 11
    assert normal["imposta_dovuta_eur"] == 2_500_000
    assert normal["imposta_credito_frequenza"] == 22
    assert normal["imposta_credito_eur"] == 1_000_000

    shifted = by_code["05"]
    assert shifted["imposta_dovuta_frequenza"] == 7
    assert shifted["imposta_dovuta_eur"] == 700_000
    assert shifted["imposta_credito_frequenza"] == 8
    assert shifted["imposta_credito_eur"] == 300_000


@pytest.mark.regression
def test_iva_clean_2015_mantiene_mappatura_12_17() -> None:
    rows = _clean(
        2016,
        [
            {
                0: "Manifattura",
                1: "03",
                2: "100",
                3: "10",
                4: "1.000",
                6: "10",
                7: "500",
                9: "10",
                10: "500",
                12: "33",
                13: "3.000",
                15: "44",
                16: "1.500",
                # Colonne successive da non usare nel 2015+
                18: "999",
                19: "9.999",
                21: "888",
                22: "8.888",
            }
        ],
    )
    row = rows[0]
    assert row["anno"] == 2015
    assert row["imposta_dovuta_frequenza"] == 33
    assert row["imposta_dovuta_eur"] == 3_000_000
    assert row["imposta_credito_frequenza"] == 44
    assert row["imposta_credito_eur"] == 1_500_000
