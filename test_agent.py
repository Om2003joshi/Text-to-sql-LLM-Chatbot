from app.agent.sql_agent import SQLAgent


agent = SQLAgent()

question = "Show all customers from India"

sql = agent.generate_query(question)

print("\nGenerated SQL:\n")
print(sql)