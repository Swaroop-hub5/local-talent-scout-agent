from langchain_core.messages import HumanMessage
from src.agent.graph import app

print("🤖 Waking up the Agent...")

# The Query: "Find me a gamer who plays RPGs"
initial_state = {
    "messages": [HumanMessage(content="Find me a gamer who plays RPGs and has high engagement.")]
}

# Run the Graph
for event in app.stream(initial_state):
    for key, value in event.items():
        print(f"\n--- Node '{key}' finished ---")
        if key == "agent":
            msg = value["messages"][0]
            print(f"Agent Thought: {msg.content}")
            if msg.tool_calls:
                print(f"Agent Wants Tool: {msg.tool_calls}")
        elif key == "tools":
            print("Tool Output: (Hidden for brevity, check DB results)")