from app.agent.prompts import build_sql_prompt

prompt = build_sql_prompt(
    "Show me all customers from India"
)

print(prompt)