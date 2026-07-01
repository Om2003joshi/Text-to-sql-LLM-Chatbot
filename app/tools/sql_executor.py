from sqlalchemy import text

from app.core.database import engine


def execute_sql(query: str):
    """
    Execute a SQL query and return the result.
    """

    with engine.connect() as conn:
        result = conn.execute(text(query))

        # If it's a SELECT query
        if result.returns_rows:
            rows = result.fetchall()
            columns = result.keys()

            data = [
                dict(zip(columns, row))
                for row in rows
            ]

            return {
                "success": True,
                "data": data
            }

        # For INSERT, UPDATE, DELETE, etc.
        conn.commit()

        return {
            "success": True,
            "message": "Query executed successfully."
        }