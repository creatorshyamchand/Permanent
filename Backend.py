import os
import json
import time
import threading
import duckdb
import uvicorn
from fastapi import FastAPI, HTTPException, Query

PARQUET_PATH = "/content/data_store/users_data.parquet"

if not os.path.exists(PARQUET_PATH):
    raise FileNotFoundError(f"Parquet file nahi mili: {PARQUET_PATH}")

db_lock = threading.Lock()
con = duckdb.connect(database=":memory:")
con.execute("PRAGMA threads=4;")
con.execute("PRAGMA memory_limit='8GB';")
con.execute(f"CREATE OR REPLACE VIEW users_view AS SELECT * FROM read_parquet({json.dumps(PARQUET_PATH)})")

# row[0] = column_name
table_cols = [row[0] for row in con.execute("DESCRIBE users_view").fetchall()]
desired_cols = ["mobile", "name", "fname", "address", "alt", "circle", "id", "email"]
select_cols = [c for c in desired_cols if c in table_cols]
if not select_cols:
    select_cols = table_cols

search_col = "mobile" if "mobile" in table_cols else table_cols[0]

def run_search(mobile: str):
    t0 = time.time()
    clean = mobile.strip()
    if not clean.isdigit() or len(clean) > 10:
        raise HTTPException(status_code=400, detail="Invalid mobile number")

    proj_sql = ", ".join(f'"{c}"' for c in select_cols)
    query = f"""
        SELECT {proj_sql}
        FROM users_view
        WHERE CAST("{search_col}" AS VARCHAR) = ?
        LIMIT 1
    """
    with db_lock:
        rows = con.execute(query, [clean]).fetchall()
        col_names = [desc[0] for desc in con.description] if con.description else select_cols

    if not rows:
        return {
            "mobile": clean,
            "time_sec": round(time.time() - t0, 3),
            "results": []
        }

    record = dict(zip(col_names, rows[0]))
    return {
        "mobile": clean,
        "time_sec": round(time.time() - t0, 3),
        "results": [record]
    }

app = FastAPI(title="Super Fast Search API - Local Parquet")

@app.get("/")
def home():
    return {
        "status": "ok",
        "parquet_path": PARQUET_PATH,
        "columns": select_cols
    }

@app.get("/search")
async def search_query(mobile: str = Query(..., description="Enter mobile number to search")):
    try:
        return run_search(mobile)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/search/{mobile}")
async def search_path(mobile: str):
    try:
        return run_search(mobile)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

def start_server():
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="warning")

server_thread = threading.Thread(target=start_server, daemon=True)
server_thread.start()
time.sleep(1.5)
print("Backend running at http://127.0.0.1:8000 | File:", PARQUET_PATH)