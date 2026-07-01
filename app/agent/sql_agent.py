from app.agent.prompts import build_sql_prompt
from app.agent.llm import generate_sql

from app.services.sql_executor import execute_sql


class SQLAgent:
    """
    AI SQL Agent responsible for converting
    natural language into SQL and executing it.
    """

    def ask(self, user_question: str):
        """
        Answer a user's question using the database.
        """

        # Step 1: Build prompt
        prompt = build_sql_prompt(user_question)

        # Step 2: Generate SQL
        sql = generate_sql(prompt)

        # Step 3: Execute SQL
        result = execute_sql(sql)

        return {
            "question": user_question,
            "sql": sql,
            "result": result,
        }