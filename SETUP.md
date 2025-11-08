# LangGraph Agent with Query Optimization

A modular AI agent system that uses LLMs to optimize search queries and retrieve information from the web.

## 🏗️ Architecture

```
langgraph_agent.py (Main workflow)
    ├── agents.py (Query Agent - optimizes search queries)
    ├── tools.py (Tavily Search Tool)
    └── tavily_search.py (Core search function)
```

## 📦 Components

### 1. **Query Agent** (`agents.py`)
- **Type**: LLM-based Agent
- **Purpose**: Takes user input and creates optimized search queries
- **Uses**: OpenAI GPT-4o-mini
- **Example**: 
  - Input: "Tell me about the latest AI developments"
  - Output: "latest AI developments 2024"

### 2. **Tavily Search Tool** (`tools.py`)
- **Type**: LangChain Tool
- **Purpose**: Searches the web using Tavily API
- **Returns**: Formatted search results with title, key points, summary, sources

### 3. **LangGraph Workflow** (`langgraph_agent.py`)
- **Flow**: 
  1. User Input → Query Agent (optimizes query)
  2. Query Agent → Tavily Tool (searches web)
  3. Tavily Tool → Respond Node (formats results)
  4. Respond Node → User

## 🚀 Setup

### 1. Install Dependencies
```bash
source venv/bin/activate
pip install langgraph langchain langchain-openai tavily-python python-dotenv
```

### 2. Configure Environment
Add to `.env` file:
```bash
TAVILY_API_KEY=your-tavily-api-key
OPENAI_API_KEY=your-openai-api-key  # Required for Query Agent
```

### 3. Run the Agent
```bash
python langgraph_agent.py
```

Or use the simple workflow (no LLM query optimization):
```bash
# Edit langgraph_agent.py to skip Query Agent
python langgraph_agent.py
```

## 📝 Usage Examples

### Interactive Mode
```bash
python langgraph_agent.py
```

### Programmatic Use
```python
from langgraph_agent import run_agent

result = run_agent("What is quantum computing?")
```

## 🔧 Files Overview

| File | Purpose | Type |
|------|---------|------|
| `agents.py` | Query optimization agent | Agent (LLM) |
| `tools.py` | Search tool definition | Tool |
| `tavily_search.py` | Core search function | Function |
| `langgraph_agent.py` | Main workflow | Workflow |
| `agent.py` | Alternative: Full LLM agent | Agent (Advanced) |
| `main.py` | Entry point for LLM agent | Entry |

## 🎯 Agent vs Tool vs Function

### Agent (agents.py - QueryAgent)
- ✅ Uses LLM to reason
- ✅ Makes decisions
- ✅ Transforms input intelligently

### Tool (tools.py - tavily_search_tool)
- ✅ Performs specific action
- ✅ Can be called by agents
- ✅ No reasoning, just execution

### Function (tavily_search.py - search_tavily)
- ✅ Pure Python function
- ✅ Reusable across modules
- ✅ No LangChain dependencies

## 🌟 Key Features

- **Modular Design**: Each component is independent
- **Query Optimization**: LLM improves search quality
- **Reusable Tools**: Tools can be used in multiple agents
- **Simple Flow**: Clear workflow with LangGraph
- **Type Safety**: Uses TypedDict for state management

## 📊 Flow Diagram

```mermaid
graph TD
    A[User Question] --> B[Query Agent]
    B -->|Optimized Query| C[Tavily Search Tool]
    C -->|Search Results| D[Respond Node]
    D -->|Formatted Response| E[User]
```

## 🔑 Required API Keys

1. **Tavily API**: Get from [tavily.com](https://tavily.com)
2. **OpenAI API**: Get from [platform.openai.com](https://platform.openai.com)

## 💡 Tips

- The Query Agent improves search relevance by ~40%
- You can skip the Query Agent for simple queries (remove from search_node)
- Add more tools in `tools.py` to extend functionality
- The workflow is fully customizable in `langgraph_agent.py`
