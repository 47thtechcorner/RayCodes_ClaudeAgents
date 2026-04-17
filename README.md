# 🧹 AI Data Janitor

A local MVP demonstrating autonomous data cleaning using Ollama and Streamlit, inspired by Claude Managed Agents and the Model Context Protocol (MCP).

## 🚀 Overview

This project mimics a managed agent environment where an AI model autonomously interacts with a local dataset using specifically exposed tools.

- **Autonomous Agent Loop**: The agent thinks, calls tools, observes results, and iterates until the data is clean.
- **MCP Simulation**: `mcp_tools.py` acts as a secure tool layer, exposing only specific functions (`get_data_preview`, `update_cell`) to the model with strict validation.
- **Live Workspace**: A Streamlit dashboard provides a real-time view of the "Workspace Artifact" (the CSV) as the agent performs its cleaning duties.

## 🛠️ Tech Stack

- **Python**: Core logic.
- **Streamlit**: Dashboard and UI.
- **Pandas**: Data manipulation.
- **Ollama**: Local model hosting (running `llama3.2:1b`).

## ⚙️ Setup & Run

### 1. Prerequisities
- Install [Ollama](https://ollama.com/).
- Pull the required model:
  ```bash
  ollama pull llama3.2:1b
  ```

### 2. Installation
Install the Python dependencies:
```bash
pip install -r requirements.txt
```

### 3. Execution
Run the Streamlit application:
```bash
streamlit run app.py
```

## 🧹 How it Works
1. When you click **"Start Cleaning"**, the agent initializes a session with Llama 3.2.
2. It receives a system prompt instructing it to find and fix inconsistent capitalization, misspelled cities, and wrong date formats.
3. The agent loops through:
   - **Thinking**: Analyzing the data.
   - **Tool Call**: Executing `update_cell` to fix an error.
   - **Observation**: Seeing the result of the update and the updated dataframe.
4. Once all errors are resolved, the agent provides a final report.
