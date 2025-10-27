import duckdb
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "crypto.duckdb"

def get_connection():
    return duckdb.connect(str(DB_PATH))

def run_query(query: str):
    con = get_connection()
    return con.execute(query).fetchdf()
