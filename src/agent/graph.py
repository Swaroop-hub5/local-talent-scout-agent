from langgraph.graph import StateGraph, END
from src.models.schemas import AgentState
from src.agent.nodes import agent_node, tool_node

# 1. Define the Router Logic
def should_continue(state: AgentState):
    """
    Look at the last message. If it has tool_calls, go to 'tools'.
    Otherwise, we are done.
    """
    last_message = state.messages[-1]
    if last_message.tool_calls:
        return "tools"
    return END

# 2. Build the Graph
workflow = StateGraph(AgentState)

# Add Nodes
workflow.add_node("agent", agent_node)
workflow.add_node("tools", tool_node)

# Set Entry Point
workflow.set_entry_point("agent")

# Add Edges (The Logic Flow)
workflow.add_conditional_edges(
    "agent",
    should_continue,
    {
        "tools": "tools",
        END: END
    }
)

# After tools run, always go back to agent to summarize results
workflow.add_edge("tools", "agent")

# 3. Compile the Graph (This creates the runnable application)
app = workflow.compile()