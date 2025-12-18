from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage
# --- FIX: Use the new dedicated library ---
from langchain_ollama import ChatOllama  
from src.models.schemas import AgentState
from src.agent.tools import find_talent, draft_outreach_email
import json

# 1. Initialize the LLM
# We use 'llama3' which supports tool calling natively
llm = ChatOllama(model="llama3.2:latest", base_url="http://localhost:11434", temperature=0)

# 2. Bind tools to the LLM
# This will now work because langchain_ollama supports bind_tools
tools = [find_talent, draft_outreach_email]
llm_with_tools = llm.bind_tools(tools)

# --- NODE 1: THE REASONING ENGINE ---
def agent_node(state: AgentState):
    """
    Decides what to do next: Call a tool OR answer the user.
    """
    messages = state.messages
    
    # We enforce a system prompt to define the persona
    if not messages or not isinstance(messages[0], SystemMessage):
        sys_msg = SystemMessage(content=(
            "You are a Senior Talent Scout. You have access to specific tools:\n"
            "1. 'find_talent': Use this ONLY when searching for new creators.\n"
            "2. 'draft_outreach_email': Use this IMMEDIATELY if the user mentions 'draft', 'email', 'write to', or 'contact'.\n"
            "   - DO NOT search again if the user asks to email someone you just found.\n"
            "   - Just pick the name and call the email tool directly.\n"
            "3. If you find creators, summarize their key stats."
        ))
        messages = [sys_msg] + messages
    
    # Call the LLM
    response = llm_with_tools.invoke(messages)
    
    # Return the new message to append to history
    return {"messages": [response]}

# --- NODE 2: THE TOOL EXECUTOR ---
def tool_node(state: AgentState):
    """
    Executes the tool requested by the agent.
    """
    last_message = state.messages[-1]
    
    # If the LLM didn't ask for a tool, this node shouldn't have been called.
    if not last_message.tool_calls:
        return {"messages": []}
    
    results = []
    for tool_call in last_message.tool_calls:
        if tool_call["name"] == "find_talent":
            # Execute our Python function
            tool_result = find_talent.invoke(tool_call["args"])
            
            # Create a message to feed back to the LLM
            message = ToolMessage(
                tool_call_id=tool_call["id"],
                content=str(tool_result),
                name="find_talent"
            )
            results.append(message)
            
    return {"messages": results}