from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parents[1]
con = duckdb.connect(str(ROOT / "data" / "ber.duckdb"), read_only=True)
(ROOT / "dashboard").mkdir(exist_ok=True)

df = con.sql("""
SELECT county, dwelling_type, 
    CASE
        WHEN year_built < 1919 THEN 'pre-1919'
        WHEN year_built < 1946 THEN '1919-1945'
        WHEN year_built < 1961 THEN '1946-1960'
        WHEN year_built < 1981 THEN '1961-1980'
        WHEN year_built < 2001 THEN '1981-2000'
        WHEN year_built < 2011 THEN '2001-2010'
        ELSE '2011+'
    END AS period, 
    CASE
        WHEN year_built < 1919 THEN 1
        WHEN year_built < 1946 THEN 2
        WHEN year_built < 1961 THEN 3
        WHEN year_built < 1981 THEN 4
        WHEN year_built < 2001 THEN 5
        WHEN year_built < 2011 THEN 6
        ELSE 7
     END AS period_order,
    COUNT(*) AS homes,
    COUNT(*) FILTER (WHERE energy_rating IN ('F','G')) AS fg_homes
FROM ber_clean
WHERE year_built BETWEEN 1700 AND 2026 AND dwelling_type NOT IN ('House', 'Apartment')
GROUP BY county, dwelling_type, period, period_order""").df()

df.to_csv(ROOT / "dashboard" / "ber_summary.csv", index=False)
print(f"ber_summary.csv: {len(df):,} rows")