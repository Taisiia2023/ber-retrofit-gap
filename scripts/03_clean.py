"""
Step 3: build a clean table (ber_clean) from ber_raw.
Keeps only the columns needed for the analysis, trims text,
converts numbers and merges Dublin districts and cities into counties.

Usage:
    python scripts/03_clean.py
"""

from pathlib import Path

import duckdb

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "ber.duckdb"
con = duckdb.connect(str(DB_PATH))

con.execute("""
CREATE OR REPLACE TABLE ber_clean AS
SELECT
    CASE
        WHEN TRIM(CountyName) LIKE 'Dublin%' THEN 'Co. Dublin'
        WHEN TRIM(CountyName) = 'Cork City' THEN 'Co. Cork'
        WHEN TRIM(CountyName) = 'Galway City' THEN 'Co. Galway'
        WHEN TRIM(CountyName) = 'Limerick City' THEN 'Co. Limerick'
        WHEN TRIM(CountyName) = 'Waterford City' THEN 'Co. Waterford'
        ELSE TRIM(CountyName)
    END AS county,
    TRIM(DwellingTypeDescr) AS dwelling_type,
    TRY_CAST(Year_of_Construction AS INT) AS year_built,
    TRIM(EnergyRating) AS energy_rating,
    TRY_CAST(BerRating AS DOUBLE) AS ber_kwh_m2,
    TRIM(MainSpaceHeatingFuel) AS heating_fuel
FROM ber_raw
""")

rows = con.execute("SELECT COUNT(*) FROM ber_clean").fetchone()[0]
print(f"ber_clean: {rows:,} rows")
con.close()