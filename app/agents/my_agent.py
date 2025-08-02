from openai import OpenAI
# from openai_agents import AgentsClient
from app.tools.analyze_csv_tool import tool_definition

client = OpenAI()
# agents_client = AgentsClient(client)
agents_client = client
agent = agents_client.agents.create(
    name="CSV Analyst Agent",
    instructions="You are an expert analyst agent. Use the tool to analyze the dataset.",
    tools=[tool_definition],
)

print(f"✅ Agent created with ID: {agent.id}")