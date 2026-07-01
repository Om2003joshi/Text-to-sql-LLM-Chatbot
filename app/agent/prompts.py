from app.agent.schema import get_database_schema


def build_sql_prompt(user_question: str) -> str:
    """
    Build a prompt for the LLM using the
    database schema and the user's question.
    """

    schema = get_database_schema()

    schema_text = ""

    for table_name, columns in schema.items():

        schema_text += f'\nTable: "{table_name}"\n'

        schema_text += "Columns:\n"

        for column in columns:
            schema_text += (
                f'- "{column["name"]}" '
                f'({column["type"]})\n'
            )

    prompt = f"""
You are an expert PostgreSQL SQL assistant.

Your task is to convert the user's question into a valid PostgreSQL SQL query.

Rules:
- Return ONLY the SQL query.
- Do NOT explain anything.
- Do NOT use markdown.
- Do NOT use ```sql fences.
- Always wrap table names in double quotes.
- Always wrap column names in double quotes.
- Preserve the exact capitalization and spacing of table and column names.
- Use only the tables and columns provided in the schema below.
- If filtering text values, use single quotes.
- Generate only SELECT queries.
- Never generate INSERT, UPDATE, DELETE, DROP, ALTER, CREATE, or TRUNCATE statements.

Database Schema:

{schema_text}

User Question:
{user_question}

SQL:
"""

    return prompt