from fastapi import APIRouter, UploadFile, File
from sqlalchemy import text

from app.core.database import engine
from app.ingestion.loader import upload_file
from app.tools.sql_executor import execute_sql

router = APIRouter()


@router.get("/db/check")
def check_database():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT version();"))
        version = result.scalar()

    return {
        "status": "Connected Successfully",
        "database": version
    }


@router.post("/upload")
async def upload(file: UploadFile = File(...)):
    return await upload_file(file)


@router.get("/test-sql")
def test_sql():
    query = """
        SELECT *
        FROM customers_100
        LIMIT 5;
    """

    return execute_sql(query)