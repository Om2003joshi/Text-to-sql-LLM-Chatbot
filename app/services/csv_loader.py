import re

import pandas as pd
from sqlalchemy import (
    MetaData,
    Table,
    Column,
    Integer,
    Float,
    Boolean,
    DateTime,
    Text,
)

from app.core.database import engine


class CSVLoader:
    """
    Handles loading CSV files into PostgreSQL.
    """

    def __init__(self):
        self.engine = engine
        self.metadata = MetaData()

    # -------------------------------------------------------
    # Read CSV
    # -------------------------------------------------------

    def read_csv(self, file_path: str) -> pd.DataFrame:
        """
        Reads a CSV file using multiple encodings.
        """

        encodings = [
            "utf-8",
            "utf-8-sig",
            "cp1252",
            "latin1",
        ]

        last_error = None

        for encoding in encodings:
            try:
                print(f"Trying encoding: {encoding}")

                return pd.read_csv(
                    file_path,
                    encoding=encoding,
                )

            except UnicodeDecodeError as e:
                last_error = e

        raise last_error

    # -------------------------------------------------------
    # Clean Column Names
    # -------------------------------------------------------

    def clean_columns(self, df: pd.DataFrame) -> pd.DataFrame:

        cleaned_columns = []

        for column in df.columns:

            column = column.strip().lower()

            column = re.sub(r"[^\w]+", "_", column)

            column = re.sub(r"_+", "_", column)

            column = column.strip("_")

            cleaned_columns.append(column)

        df.columns = cleaned_columns

        return df

    # -------------------------------------------------------
    # Clean Table Name
    # -------------------------------------------------------

    def clean_table_name(self, table_name: str) -> str:

        table_name = table_name.strip().lower()

        table_name = re.sub(r"[^\w]+", "_", table_name)

        table_name = re.sub(r"_+", "_", table_name)

        return table_name.strip("_")

    # -------------------------------------------------------
    # Infer SQL Types
    # -------------------------------------------------------

    def infer_sqlalchemy_types(self, df: pd.DataFrame):

        column_types = {}

        for column in df.columns:

            dtype = df[column].dtype

            if pd.api.types.is_integer_dtype(dtype):

                column_types[column] = Integer

            elif pd.api.types.is_float_dtype(dtype):

                column_types[column] = Float

            elif pd.api.types.is_bool_dtype(dtype):

                column_types[column] = Boolean

            elif pd.api.types.is_datetime64_any_dtype(dtype):

                column_types[column] = DateTime

            else:

                column_types[column] = Text

        return column_types

    # -------------------------------------------------------
    # Create Table
    # -------------------------------------------------------

    def create_table(
        self,
        table_name: str,
        column_types: dict,
        replace: bool = True,
    ):

        self.metadata.clear()

        table = Table(
            table_name,
            self.metadata,
            *[
                Column(column, dtype)
                for column, dtype in column_types.items()
            ],
        )

        if replace:
            table.drop(self.engine, checkfirst=True)

        self.metadata.create_all(self.engine)

        return table

    # -------------------------------------------------------
    # Insert Rows
    # -------------------------------------------------------

    def insert_rows(
        self,
        table,
        df: pd.DataFrame,
    ):

        records = df.to_dict(orient="records")

        with self.engine.begin() as conn:

            conn.execute(
                table.insert(),
                records,
            )

    # -------------------------------------------------------
    # Main Loader
    # -------------------------------------------------------

    def load_csv(
        self,
        file_path: str,
        table_name: str,
        replace: bool = True,
    ):

        print("\nReading CSV...")

        df = self.read_csv(file_path)

        print("Cleaning column names...")

        df = self.clean_columns(df)

        print("Preparing table...")

        table_name = self.clean_table_name(table_name)

        column_types = self.infer_sqlalchemy_types(df)

        table = self.create_table(
            table_name,
            column_types,
            replace,
        )

        print("Inserting rows into PostgreSQL...")

        self.insert_rows(
            table,
            df,
        )

        print("Done.\n")

        return {
            "status": "success",
            "table_name": table_name,
            "rows": len(df),
            "columns": list(df.columns),
        }