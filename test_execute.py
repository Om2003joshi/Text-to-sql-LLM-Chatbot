from app.agent.sql_agent import SQLAgent


agent = SQLAgent()

response = agent.ask(
    "Show me all customers from India"
)

print("\nQuestion:")
print(response["question"])

print("\nGenerated SQL:")
print(response["sql"])

print("\nResults:")
for row in response["result"]:
    print(row)