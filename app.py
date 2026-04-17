import streamlit as st
import pandas as pd
import ollama
import mcp_tools
import time

# Page Config
st.set_page_config(layout="wide", page_title="AI Data Janitor")

# Custom CSS for mimicking the "Managed Agent" UI
st.markdown("""
<style>
    .agent-log {
        background-color: #1e1e1e;
        color: #d4d4d4;
        padding: 10px;
        border-radius: 5px;
        font-family: 'Courier New', Courier, monospace;
        margin-bottom: 10px;
        border-left: 4px solid #007acc;
    }
    .agent-status {
        font-weight: bold;
        color: #007acc;
    }
</style>
""", unsafe_allow_html=True)

# Application Header
st.title("🧹 AI Data Janitor")
st.caption("Autonomous Agent powered by Llama 3.2 & MCP Tools")

# Main columns
col_left, col_right = st.columns([1, 1.5])

with col_left:
    st.subheader("🤖 Agent Console")
    start_btn = st.button("Start Cleaning", type="primary", use_container_width=True)
    
    log_area = st.container()

with col_right:
    st.subheader("📄 Workspace Artifact")
    data_area = st.empty()

def refresh_data():
    import os
    target = "cleaned_data.csv" if os.path.exists("cleaned_data.csv") else "messy_data.csv"
    df = pd.read_csv(target)
    data_area.dataframe(df, use_container_width=True)

# Initial data load
refresh_data()

def agent_loop():
    messages = [
        {
            "role": "system",
            "content": """You are an autonomous AI Data Janitor. Your goal is to clean the dataset 'messy_data.csv'.
            1. Use 'get_data_preview' to see the current data.
            2. Identify formatting errors:
               - Inconsistent capitalization in 'name'.
               - Misspelled city names.
               - Inconsistent date formats in 'join_date' (standardize to YYYY-MM-DD).
            3. Use 'update_cell' to correct these errors one by one into the cleaned file.
            4. Be meticulous. Once the data is pristine, provide a final summary of your work."""
        },
        {
            "role": "user",
            "content": "Start the cleaning process."
        }
    ]

    with log_area:
        st.info("Initializing workspace...")
        # Reset cleaned data for a fresh run
        import shutil
        import os
        if os.path.exists("messy_data.csv"):
            shutil.copy("messy_data.csv", "cleaned_data.csv")
        refresh_data()
        
        st.info("Agent started...")
        
        while True:
            # 1. Thinking (No spinner for "think=false" feel as requested)
            response = ollama.chat(
                model='llama3.2:1b',
                messages=messages,
                tools=mcp_tools.tools,
            )
            
            # Add assistant message to history
            assistant_message = response['message']
            messages.append(assistant_message)
            
            # Check for tool calls
            if not assistant_message.get('tool_calls'):
                st.success("✅ Cleaning Complete!")
                st.markdown(f"**Final Response:** {assistant_message['content']}")
                break
            
            # 2. Executing Tools
            for tool in assistant_message['tool_calls']:
                function_name = tool['function']['name']
                # Ollama tool calls use 'arguments' instead of 'parameters'
                arguments = tool['function']['arguments']
                
                st.markdown(f"<div class='agent-log'><span class='agent-status'>Calling Tool:</span> {function_name}({arguments})</div>", unsafe_allow_html=True)
                
                # Dynamic function execution
                if function_name in mcp_tools.available_functions:
                    function_to_call = mcp_tools.available_functions[function_name]
                    observation = function_to_call(**arguments)
                    
                    st.markdown(f"<div class='agent-log'><span class='agent-status'>Observing:</span> {observation}</div>", unsafe_allow_html=True)
                    
                    # Add tool response to messages
                    messages.append({
                        "role": "tool",
                        "content": observation,
                        "name": tool['function']['name']
                    })
                    
                    # Live refresh
                    refresh_data()
                    # Minimal delay for UI smoothness
                    time.sleep(0.1)
                else:
                    st.error(f"Tool {function_name} not found.")

if start_btn:
    agent_loop()
