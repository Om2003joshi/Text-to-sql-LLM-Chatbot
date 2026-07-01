from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
from pathlib import Path

from app.services.csv_loader import CSVLoader

router = APIRouter()


UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    """
    Upload a CSV file and load it into PostgreSQL.
    """

    # Check file extension
    if not file.filename.endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed."
        )

    # Save uploaded file
    file_path = UPLOAD_DIR / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Table name = filename without .csv
    table_name = file.filename.replace(".csv", "")

    loader = CSVLoader()

    result = loader.load_csv(
        file_path=str(file_path),
        table_name=table_name
    )

    return result