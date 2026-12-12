"""
Step 1: load the raw SEAI BER public dataset into a local DuckDB database.

Every column is loaded as text (VARCHAR) on purpose: the raw file is messy
(padded strings, blanks, mixed formats), so types are fixed later in a
separate cleaning step instead of letting the loader guess.

Usage:
    python scripts/01_load_raw.py [path/to/BERPublicsearch.txt]
"""

import sys
import time
from pathlib import Path

import duckdb

PROJECT_DIR = Path(__file__).resolve().parents[1]
DEFAULT_RAW = Path.home() / "Downloads" / "BERPublicsearch.txt"
DB_PATH = PROJECT_DIR / "data" / "ber.duckdb"


def main() -> None:
    raw_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_RAW
    if not raw_path.exists():
        sys.exit(f"Raw file not found: {raw_path}")

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(DB_PATH))

    start = time.time()
    con.execute(
        """
        CREATE OR REPLACE TABLE ber_raw AS
        SELECT *
        FROM read_csv(
            ?,
            delim = '\t',
            header = true,
            all_varchar = true,
            quote = '',
            ignore_errors = true,
            store_rejects = true
        )
        """,
        [str(raw_path)],
    )
    elapsed = time.time() - start

    rows = con.execute("SELECT COUNT(*) FROM ber_raw").fetchone()[0]
    cols = len(con.execute("DESCRIBE ber_raw").fetchall())
    # reject_errors is a temporary table: keep a permanent copy for later checks
    con.execute(
        "CREATE OR REPLACE TABLE ber_load_rejects AS SELECT * FROM reject_errors"
    )
    rejects = con.execute("SELECT COUNT(*) FROM ber_load_rejects").fetchone()[0]

    print(f"Loaded {rows:,} rows x {cols} columns in {elapsed:.0f}s")
    print(f"Rejected lines: {rejects:,}")
    print(f"Database: {DB_PATH}")
    con.close()


if __name__ == "__main__":
    main()
