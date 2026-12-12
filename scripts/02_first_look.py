"""
Step 2: first look at the raw BER table. Prints a quick profile of the key
columns so we know what needs cleaning before any analysis.

Usage:
    python scripts/02_first_look.py
"""

from pathlib import Path

import duckdb

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "ber.duckdb"
con = duckdb.connect(str(DB_PATH), read_only=True)


def show(title: str, sql: str) -> None:
    print(f"\n=== {title} ===")
    print(con.sql(sql))


show(
    "Why lines were rejected",
    """
    SELECT error_type, COUNT(*) AS n, ANY_VALUE(error_message) AS example
    FROM ber_load_rejects GROUP BY 1 ORDER BY 2 DESC
    """,
)

show(
    "Energy rating distribution",
    """
    SELECT TRIM(EnergyRating) AS rating, COUNT(*) AS homes
    FROM ber_raw GROUP BY 1 ORDER BY 1
    """,
)

show(
    "Counties (top 30)",
    """
    SELECT TRIM(CountyName) AS county, COUNT(*) AS homes
    FROM ber_raw GROUP BY 1 ORDER BY 2 DESC LIMIT 30
    """,
)

show(
    "Dwelling types",
    """
    SELECT TRIM(DwellingTypeDescr) AS dwelling, COUNT(*) AS homes
    FROM ber_raw GROUP BY 1 ORDER BY 2 DESC
    """,
)

show(
    "Main space-heating fuel",
    """
    SELECT TRIM(MainSpaceHeatingFuel) AS fuel, COUNT(*) AS homes
    FROM ber_raw GROUP BY 1 ORDER BY 2 DESC
    """,
)

show(
    "Type of rating",
    "SELECT TRIM(TypeofRating) AS t, COUNT(*) AS homes FROM ber_raw GROUP BY 1 ORDER BY 2 DESC",
)

show(
    "Year of construction: range and suspicious values",
    """
    SELECT
        MIN(TRY_CAST(Year_of_Construction AS INT)) AS min_year,
        MAX(TRY_CAST(Year_of_Construction AS INT)) AS max_year,
        COUNT(*) FILTER (WHERE TRY_CAST(Year_of_Construction AS INT) IS NULL) AS not_a_number,
        COUNT(*) FILTER (WHERE TRY_CAST(Year_of_Construction AS INT) < 1700) AS before_1700,
        COUNT(*) FILTER (WHERE TRY_CAST(Year_of_Construction AS INT) > 2026) AS after_2026
    FROM ber_raw
    """,
)

show(
    "BER value (kWh/m2/yr): range and suspicious values",
    """
    SELECT
        MIN(TRY_CAST(BerRating AS DOUBLE)) AS min_ber,
        MEDIAN(TRY_CAST(BerRating AS DOUBLE)) AS median_ber,
        MAX(TRY_CAST(BerRating AS DOUBLE)) AS max_ber,
        COUNT(*) FILTER (WHERE TRY_CAST(BerRating AS DOUBLE) <= 0) AS zero_or_negative,
        COUNT(*) FILTER (WHERE TRY_CAST(BerRating AS DOUBLE) > 1000) AS above_1000
    FROM ber_raw
    """,
)

show(
    "Assessment dates by year",
    """
    SELECT YEAR(TRY_STRPTIME(TRIM(DateOfAssessment), '%b %d %Y %I:%M%p')) AS yr, COUNT(*) AS homes
    FROM ber_raw GROUP BY 1 ORDER BY 1
    """,
)

show(
    "Purpose of rating",
    "SELECT TRIM(PurposeOfRating) AS purpose, COUNT(*) AS homes FROM ber_raw GROUP BY 1 ORDER BY 2 DESC",
)

con.close()
