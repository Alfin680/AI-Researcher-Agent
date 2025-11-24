from app.agent import run_agent

print("--- 🤖 STARTING AI RESEARCHER ---")
query = "Find the release date of GTA 6 and write a short poem about it to gta_poem.txt"
result = run_agent(query)
print("\n--- 🏁 FINAL RESULT ---")
print(result)