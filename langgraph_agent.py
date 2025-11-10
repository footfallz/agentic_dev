#!/usr/bin/env python3
"""
LangGraph Agent with Research and Writer Workflow
1. Query Agent - Searches using Tavily tool
2. Writer Agent - Converts research into blog articles
"""

import os
from typing import TypedDict, Annotated, Optional, Sequence
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage

# Import tools and agents
from tools import get_tools
from agents import create_query_agent, create_writer_agent


# Define the state for our graph
class AgentState(TypedDict):
    """State of the agent containing messages"""
    messages: Annotated[Sequence[BaseMessage], add_messages]


def agent_node(state: AgentState) -> AgentState:
    """
    Node that uses Query Agent with bound Tavily tool.
    The agent decides whether to use tools or respond directly.
    """
    messages = state["messages"]
    last_message = messages[-1]
    
    print(f"\n📝 User input: {last_message.content}")
    
    # Create agent with tools bound
    tools = get_tools()
    query_agent = create_query_agent(tools=tools)
    
    # Let the agent decide
    response = query_agent.search(last_message.content)
    
    # Return updated state with agent's response
    return {"messages": [response]}


def should_continue(state: AgentState):
    """
    Determine if we should continue to tools or end.
    """
    messages = state["messages"]
    last_message = messages[-1]
    
    # If there are tool calls, continue to tools node
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"
    # Otherwise, we're done
    return "end"


def writer_node(state: AgentState) -> AgentState:
    """
    Node that converts research results into a blog article.
    Takes the tool results and formats them into an engaging article.
    """
    messages = state["messages"]
    
    # Get the last tool message (research results)
    tool_messages = [msg for msg in messages if hasattr(msg, 'content') and isinstance(msg.content, str)]
    
    if not tool_messages:
        return {"messages": [AIMessage(content="No research data available to write an article.")]}
    
    # Get the research content from the last tool result
    research_content = tool_messages[-1].content
    
    print(f"\n✍️ Writing blog article from research...")
    
    # Create writer agent
    writer_agent = create_writer_agent()
    
    # Write the article
    article = writer_agent.write_article(research_content)
    
    # Return updated state with article
    return {"messages": [AIMessage(content=article)]}


def create_graph() -> StateGraph:
    """
    Create and return the LangGraph workflow.
    Flow: agent -> tools -> writer -> END
    """
    # Get tools and create ToolNode (auto-executes tools)
    tools = get_tools()
    tool_node = ToolNode(tools)
    
    # Create the graph
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("agent", agent_node)
    workflow.add_node("tools", tool_node)  # ToolNode handles execution automatically
    workflow.add_node("writer", writer_node)  # Writer converts research to article
    
    # Set entry point
    workflow.set_entry_point("agent")
    
    # Add conditional edges
    workflow.add_conditional_edges(
        "agent",
        should_continue,
        {
            "tools": "tools",  # If agent calls tools, go to tools node
            "end": END  # Otherwise, end
        }
    )
    
    # After tools execute, go to writer to create article
    workflow.add_edge("tools", "writer")
    
    # After writer creates article, END
    workflow.add_edge("writer", END)
    
    # Compile the graph
    return workflow.compile()


def run_agent(query: str):
    """
    Run the agent with a query.
    
    Args:
        query: The question or search query
    """
    print("=" * 60)
    print("🤖 Research & Writer Agent Workflow")
    print("=" * 60)
    
    # Create the graph
    graph = create_graph()
    
    # Initial state
    initial_state = {
        "messages": [HumanMessage(content=query)]
    }
    
    # Run the agent
    result = graph.invoke(initial_state)
    
    # Print the final response (blog article)
    print("\n" + "=" * 60)
    print("� BLOG ARTICLE:")
    print("=" * 60)
    final_message = result["messages"][-1]
    print(final_message.content)
    print("=" * 60)
    
    return result


def main():
    """
    Main function to run the agent interactively.
    """
    print("\n👋 Welcome to Research & Writer Agent!")
    print("Flow: Research Agent (Tavily Search) → Writer Agent (Blog Article)\n")
    
    while True:
        query = input("\n💬 Enter your topic (or 'quit' to exit): ").strip()
        
        if query.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Goodbye!")
            break
        
        if not query:
            print("❌ Please enter a valid topic.")
            continue
        
        try:
            run_agent(query)
        except Exception as e:
            print(f"\n❌ Error: {e}")
            import traceback
            traceback.print_exc()


if __name__ == "__main__":
    main()
