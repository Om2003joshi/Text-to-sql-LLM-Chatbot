from fastapi import UploadFile
import pandas as pd
import re

from app.core.database import engine
from app.core.schema_cache import set_active_table, set_schema


# -------------------------
# CLEAN COLUMN / TABLE NAME
# -------------------------
def clean_name(name: str) -> str:
    name = name.lower()
    name = re.sub(r"[^a-z0-9_]+", "_", name)
    name = re.sub(r"_+", "_", name)
    return name.strip("_")


# -------------------------
# UPLOAD CSV → POSTGRES
# -------------------------
async def upload_file(file: UploadFile):

    # 1. Read CSV
    df = pd.read_csv(file.file)

    # 2. Empty check
    if df.empty:
        return {
            "status": "failed",
            "message": "CSV is empty"
        }

    # 3. Clean column names
    df.columns = [clean_name(col) for col in df.columns]

    # 4. Generate table name
    raw_name = file.filename.replace(".csv", "")
    table_name = clean_name(raw_name)

    # 5. Save to PostgreSQL
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",
        index=False,
        method="multi",
        chunksize=1000
    )

    # 6. Build schema (IMPORTANT)
    schema = [
        {"name": col, "type": str(dtype)}
        for col, dtype in zip(df.columns, df.dtypes)
    ]

    # 7. Set ACTIVE context
    set_active_table(table_name)
    set_schema(table_name, schema)

    # 8. Return response
    return {
        "status": "success",
        "message": "CSV uploaded successfully",
        "table_name": table_name,
        "rows_inserted": len(df),
        "columns": list(df.columns)
    }