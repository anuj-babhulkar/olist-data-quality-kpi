"""
Day 1 setup: load all 9 Olist CSV files into a local DuckDB database.

Usage (from the project root):
    python scripts/setup_db.py

Creates olist.duckdb in the project root, one table per CSV, then prints
row counts and compares them with the counts expected for the Kaggle release.
"""

from pathlib import Path
import sys

import duckdb

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DB_PATH = ROOT / "olist.duckdb"

# csv file name -> (table name, expected row count in the Kaggle release)
FILES = {
    "olist_orders_dataset.csv":            ("orders", 99_441),
    "olist_order_items_dataset.csv":       ("order_items", 112_650),
    "olist_order_payments_dataset.csv":    ("order_payments", 103_886),
    "olist_order_reviews_dataset.csv":     ("order_reviews", 99_224),
    "olist_customers_dataset.csv":         ("customers", 99_441),
    "olist_products_dataset.csv":          ("products", 32_951),
    "olist_sellers_dataset.csv":           ("sellers", 3_095),
    "olist_geolocation_dataset.csv":       ("geolocation", 1_000_163),
    "product_category_name_translation.csv": ("product_category_name_translation", 71),
}

# Columns that should be unique in each table (checked on Day 2, previewed here)
PRIMARY_KEYS = {
    "orders": "order_id",
    "customers": "customer_id",
    "products": "product_id",
    "sellers": "seller_id",
}


def main() -> int:
    missing = [f for f in FILES if not (DATA_DIR / f).exists()]
    if missing:
        print("Missing files in data/:")
        for f in missing:
            print(f"  - {f}")
        print("\nDownload the dataset from Kaggle and unzip it into data/ (see data/README.md).")
        return 1

    con = duckdb.connect(str(DB_PATH))
    print(f"Loading into {DB_PATH.name}\n")
    print(f"{'table':<36}{'rows':>12}{'expected':>12}  status")
    print("-" * 70)

    all_ok = True
    for csv_name, (table, expected) in FILES.items():
        path = (DATA_DIR / csv_name).as_posix()
        con.execute(f"CREATE OR REPLACE TABLE {table} AS SELECT * FROM read_csv_auto('{path}', header=true)")
        rows = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        ok = rows == expected
        all_ok &= ok
        print(f"{table:<36}{rows:>12,}{expected:>12,}  {'OK' if ok else 'CHECK'}")

    print("\nPrimary key preview (duplicates should be 0):")
    for table, key in PRIMARY_KEYS.items():
        dupes = con.execute(
            f"SELECT COUNT(*) - COUNT(DISTINCT {key}) FROM {table}"
        ).fetchone()[0]
        print(f"  {table}.{key}: {dupes:,} duplicates")

    print("\nOrder date range:")
    lo, hi = con.execute(
        "SELECT MIN(order_purchase_timestamp), MAX(order_purchase_timestamp) FROM orders"
    ).fetchone()
    print(f"  {lo}  to  {hi}")

    con.close()
    print("\nDone." if all_ok else "\nDone, but some row counts differ: note them in your Day 3 profiling.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
