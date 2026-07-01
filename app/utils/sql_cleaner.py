import re


def clean_sql(sql: str) -> str:
    """
    Remove markdown formatting from LLM responses.
    """

    sql = re.sub(r"```sql", "", sql, flags=re.IGNORECASE)
    sql = re.sub(r"```", "", sql)

    return sql.strip()