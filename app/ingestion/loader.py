from fastapi import UploadFile
import pandas as pd
from app.core.database import engine


async def upload_file(file: UploadFile):
    # 1. Read CSV into DataFrame
    df = pd.read_csv(file.file)

    # 2. Generate table name (simple version)
    table_name = file.filename.replace(".csv", "").replace("-", "_")

    # 3. Load into PostgreSQL
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",   # overwrite if table exists
        index=False
    )

    # 4. Return response
    return {
        "message": "Upload successful",
        "table_name": table_name,
        "rows_inserted": len(df),
        "columns": list(df.columns)
    }