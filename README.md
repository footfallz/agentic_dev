# LangGraph Agent with Tavily Search

A modular AI agent system built with LangGraph that intelligently searches the web using Tavily API. The agent uses LLM reasoning to decide when to search and optimizes queries for better results.

## 🚀 Features

- **Intelligent Query Agent**: LLM-based agent that optimizes search queries
- **Tool Binding**: Agent has Tavily search tool bound and decides when to use it
- **Modular Architecture**: Separate modules for agents, tools, and workflows
- **Automatic Tool Execution**: Uses LangGraph's ToolNode for seamless tool execution
- **Reusable Components**: Tools and functions can be imported across different agents

## 🏗️ Architecture

```
User Query → Query Agent (LLM) → ToolNode → Formatted Response
              ↓ decides                ↓ auto-executes
        Use Tavily tool?          Tavily Search
```

## 📂 Project Structure

```
agent_dev/
├── agents.py              # Query Agent with LLM reasoning
├── tools.py               # LangChain tools (Tavily search)
├── tavily_search.py       # Core search function (reusable)
├── langgraph_agent.py     # Main LangGraph workflow
├── test_agent.py          # Test script
├── .env                   # API keys (not in git)
├── ARCHITECTURE.md        # Mermaid diagrams
└── README.md             # This file
```

## ⚡ Quick Start

### 1. Setup Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
```

### 2. Install Dependencies

```bash
pip install langgraph langchain langchain-openai langchain-community tavily-python python-dotenv
```

### 3. Configure Environment

Create `.env` file:

```bash
TAVILY_API_KEY=your-tavily-api-key
OPENAI_API_KEY=your-openai-api-key
```

Get API keys:
- Tavily: https://tavily.com
- OpenAI: https://platform.openai.com

### 4. Run the Agent

```bash
# Interactive mode
python langgraph_agent.py

# Or run test
python test_agent.py
```

## 💡 Usage Examples

### Interactive Mode

```bash
$ python langgraph_agent.py

💬 Enter your question: What are the latest AI trends in 2024?

📝 User input: What are the latest AI trends in 2024?
🤖 Agent responding...
🔧 Agent using 1 tool(s)

📝 Agent Response:
Title: Research Summary: latest AI trends 2024
Key Points:
1. AI Trends 2024 - Forbes
2. Top AI Innovations to Watch
3. Future of AI Development

Sources:
1. https://...
2. https://...
```

### Programmatic Use

```python
from langgraph_agent import run_agent

result = run_agent("What is quantum computing?")
```

## 🧩 Key Components

### 1. Query Agent (`agents.py`)

```python
from agents import create_query_agent
from tools import get_tools

# Create agent with tools bound
tools = get_tools()
agent = create_query_agent(tools=tools)

# Agent decides when to search
response = agent.search("What is machine learning?")
```

**Features:**
- LLM-based reasoning (GPT-4o-mini)
- Automatic query optimization
- Tool binding for intelligent decision-making

### 2. Tavily Search Tool (`tools.py`)

```python
from tools import tavily_search_tool

# Can be used standalone
result = tavily_search_tool.invoke({"query": "Python programming"})
```

**Features:**
- LangChain tool decorator
- Formatted output (title, key points, sources)
- Error handling

### 3. Core Search Function (`tavily_search.py`)

```python
from tavily_search import search_tavily, ResearchSummary

# Reusable function
results = search_tavily("artificial intelligence", max_results=5)
print(results.title)
print(results.key_points)
print(results.sources)
```

**Features:**
- Returns structured `ResearchSummary` dataclass
- No LangChain dependencies
- Can be imported anywhere

## 🎯 Design Patterns

### Agent vs Tool vs Function

| Type | Purpose | Example | Has Reasoning |
|------|---------|---------|---------------|
| **Agent** | Decision making with LLM | `QueryAgent` | ✅ Yes |
| **Tool** | Specific action for agents | `tavily_search_tool` | ❌ No |
| **Function** | Pure utility function | `search_tavily()` | ❌ No |

### Why Use ToolNode?

**Before** (Manual execution - Redundant):
```python
# In langgraph_agent.py - DON'T DO THIS
for tool_call in response.tool_calls:
    result = tool.invoke(tool_call['args'])  # Manual execution
```

**After** (Automatic - Clean):
```python
# ToolNode auto-executes all tools
tool_node = ToolNode(tools)
workflow.add_node("tools", tool_node)
```

**Benefits:**
- ✅ No code duplication
- ✅ Built-in error handling
- ✅ Cleaner architecture

## 📊 Current Workflow

```
Entry Point
    ↓
Agent Node (Query Agent with bound tools)
    ├─ Analyzes user question
    ├─ Decides to use tavily_search_tool
    ├─ Creates optimized query
    ↓
Should Continue?
    ├─ Has tool calls? → Tools Node
    ├─ No tool calls? → END
    ↓
Tools Node (ToolNode)
    ├─ Auto-executes tavily_search_tool
    ├─ Returns search results
    ↓
END
```

## 🔧 Configuration

### Environment Variables

```bash
# Required
TAVILY_API_KEY=tvly-xxx          # For web search
OPENAI_API_KEY=sk-xxx            # For agent reasoning
```

### Agent Configuration

In `agents.py`:

```python
self.llm = ChatOpenAI(
    model="gpt-4o-mini",         # Change model
    temperature=0,                # Adjust creativity
    api_key=api_key
)
```

## 🧪 Testing

```bash
# Run test script
python test_agent.py

# Test individual components
python agents.py          # Test Query Agent
python tavily_search.py   # Test core search
```

## 🐛 Troubleshooting

### Common Issues

**1. "OPENAI_API_KEY not found"**
```bash
# Add to .env file
echo "OPENAI_API_KEY=your-key" >> .env
```

**2. "ModuleNotFoundError: No module named 'langgraph'"**
```bash
pip install langgraph langchain langchain-openai langchain-community
```

**3. Agent loops infinitely**
- Ensure workflow ends after tools: `workflow.add_edge("tools", END)`
- Don't route back to agent after tool execution (causes recursion)

**4. SSL Warning (urllib3)**
- This is just a warning, not an error
- Safe to ignore or upgrade Python to 3.10+

## 🛠️ Tech Stack

- **LangGraph**: Workflow orchestration
- **LangChain**: Tool framework and LLM integration
- **OpenAI GPT-4o-mini**: Agent reasoning
- **Tavily API**: Web search
- **Python 3.9+**: Core language

## 🚀 Future Enhancements

- [ ] Add more search tools (Google, Bing)
- [ ] Implement conversation memory
- [ ] Add streaming responses
- [ ] Create web UI with Gradio/Streamlit
- [ ] Add result caching
- [ ] Multi-turn conversations with agent

## 📄 License

MIT License - feel free to use in your projects!

## 🙏 Acknowledgments

- [LangGraph](https://github.com/langchain-ai/langgraph) for workflow orchestration
- [LangChain](https://github.com/langchain-ai/langchain) for LLM framework
- [Tavily](https://tavily.com) for search API
- [OpenAI](https://openai.com) for GPT models

---

**Built with ❤️ using LangGraph, LangChain, and Python**
