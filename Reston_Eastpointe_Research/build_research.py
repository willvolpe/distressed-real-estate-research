"""Run from this folder: python3 build_research.py. Uses standard-library SQLite."""
from pathlib import Path
import csv
import sqlite3

ROOT = Path(__file__).resolve().parent
DB = ROOT / "eastpointe.sqlite"
tables = {
    "sources": ("source_id TEXT PRIMARY KEY, title TEXT, url TEXT, source_date TEXT, notes TEXT", "source_id,title,url,source_date,notes"),
    "observations": ("metric TEXT, period TEXT, value REAL, unit TEXT, status TEXT, source_id TEXT REFERENCES sources(source_id), notes TEXT", "metric,period,value,unit,status,source_id,notes"),
    "assessments": ("tax_year INTEGER PRIMARY KEY, land_usd INTEGER, building_usd INTEGER, total_usd INTEGER, source_id TEXT REFERENCES sources(source_id)", "tax_year,land_usd,building_usd,total_usd,source_id"),
    "transactions": ("sale_date TEXT PRIMARY KEY, price_usd INTEGER, deed_book TEXT, deed_page TEXT, notes TEXT, source_id TEXT REFERENCES sources(source_id)", "sale_date,price_usd,deed_book,deed_page,notes,source_id"),
    "events": ("period TEXT, event TEXT, source_id TEXT REFERENCES sources(source_id), status TEXT", "period,event,source_id,status"),
}
with sqlite3.connect(DB) as con:
    con.execute("PRAGMA foreign_keys=ON")
    # Refresh only the five named tables in this case-study database.
    for table in reversed(tables):
        con.execute(f"DROP TABLE IF EXISTS {table}")
    for table, (schema, columns) in tables.items():
        con.execute(f"CREATE TABLE {table} ({schema})")
        with (ROOT / f"{table}.csv").open(newline="", encoding="utf-8") as f:
            rows = csv.DictReader(f)
            names = columns.split(",")
            con.executemany(f"INSERT INTO {table} ({columns}) VALUES ({','.join('?' for _ in names)})", ([row[k] or None for k in names] for row in rows))
    assert not con.execute("PRAGMA foreign_key_check").fetchall()
    assert not con.execute("SELECT * FROM assessments WHERE land_usd+building_usd<>total_usd").fetchall()
    print("Assessment history:")
    for row in con.execute("SELECT tax_year, total_usd FROM assessments WHERE tax_year >= 2016 ORDER BY tax_year"):
        print(f"{row[0]}: ${row[1]:,}")
    principal = con.execute("SELECT value FROM observations WHERE metric='principal_balance' AND period='2026-11'").fetchone()[0]
    appraisal = con.execute("SELECT value FROM observations WHERE metric='appraisal' AND period='2025-12-12'").fetchone()[0]
    print(f"Implied LTV: {principal/appraisal:.1%}")
    print(f"Principal less appraisal: ${principal-appraisal:,.0f}")
    print(f"Illustrative refinance gap at 65% LTV: ${principal-appraisal*.65:,.0f}")
    print(f"Database ready: {DB}")
