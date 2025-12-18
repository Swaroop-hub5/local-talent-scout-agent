import streamlit as st
import sys
import os

# 1. Setup Python Path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# --- UPDATE: Added 'ToolMessage' to imports ---
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from src.agent.graph import app as agent_app

# 2. Page Config
st.set_page_config(page_title="Talent Scout AI", page_icon="🕵️‍♀️", layout="wide")

# 3. Sidebar
with st.sidebar:
    st.header("🕵️‍♀️ Talent Scout AI")
    st.markdown("""
        **Capabilities:**
        - 🧠 **Llama 3.2 Reasoning**
        - 🔍 **Vector Search (10k Profiles)**
        - 📧 **Auto-Draft Emails**
    """)
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
    st.markdown("---")
    st.markdown("Built with **LangGraph** & **Ollama**")

# 4. Initialize State
if "messages" not in st.session_state:
    st.session_state.messages = []

# 5. Display Chat History
st.title("Find the Perfect Creator")
st.markdown("Ask me to find influencers or **draft emails** for them.")

for message in st.session_state.messages:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.markdown(message.content)
    elif isinstance(message, AIMessage) and message.content:
        with st.chat_message("assistant"):
            st.markdown(message.content)
    # --- UPDATE: Display past Tool Outputs (Emails) ---
    elif isinstance(message, ToolMessage):
        with st.chat_message("assistant"):
            with st.expander("🛠️ Tool Output", expanded=False):
                st.markdown(message.content)

# 6. Chat Logic
if prompt := st.chat_input("Ex: 'Draft an email to Jennifer Thompson'"):
    
    # A. User Message
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.markdown(prompt)

    # B. Generate Response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        with st.status("🔍 Agent is thinking...", expanded=True) as status:
            try:
                inputs = {"messages": st.session_state.messages}
                result = agent_app.invoke(inputs)
                
                # --- UPDATE: Iterate through interaction to find Tool Outputs ---
                for msg in result["messages"]:
                    if isinstance(msg, ToolMessage):
                        # This captures the email draft even if the Agent is silent
                        status.write(f"✅ Executed Tool: {msg.name}")
                        with st.expander("✨ Generated Content", expanded=True):
                            st.markdown(msg.content)
                            
                        # Ensure it gets saved to history so it stays on screen
                        if msg not in st.session_state.messages:
                             st.session_state.messages.append(msg)

                # Get Final Response
                final_response = result["messages"][-1]
                status.update(label="Complete!", state="complete", expanded=False)
                
                # If Agent speaks, show it. If silent, the Tool Output above is enough.
                if final_response.content:
                    message_placeholder.markdown(final_response.content)
                
                st.session_state.messages.append(final_response)

            except Exception as e:
                status.update(label="❌ Error", state="error")
                st.error(f"Error: {str(e)}")