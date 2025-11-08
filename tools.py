#!/usr/bin/env python3
"""
Tools Module - LangChain Tools for the Agent
Contains reusable tools that agents can use
"""

from langchain_core.tools import tool
from tavily_search import search_tavily, ResearchSummary


@tool
def tavily_search_tool(query: str) -> str:
    """
    Search the web using Tavily API for relevant information.
    
    Use this tool when you need to:
    - Find current information about a topic
    - Research a question
    - Get factual data from the web
    
    Args:
        query: The search query or question to look up
    
    Returns:
        A formatted string with search results including title, key points, summary, and sources
    """
    try:
        # Use our reusable search function
        results = search_tavily(query, max_results=3)
        
        # Format the results as a string for the agent
        formatted_response = f"""Title: {results.title}

Key Points:
"""
        for idx, point in enumerate(results.key_points, 1):
            formatted_response += f"{idx}. {point}\n"
        
        formatted_response += f"\nSummary:\n{results.body[:800]}\n"
        
        formatted_response += "\nSources:\n"
        for idx, source in enumerate(results.sources[:3], 1):
            formatted_response += f"{idx}. {source}\n"
        
        return formatted_response
        
    except Exception as e:
        return f"Error searching: {str(e)}"


# List of all available tools
TOOLS = [tavily_search_tool]


def get_tools():
    """
    Get all available tools for the agent.
    
    Returns:
        List of LangChain tools
    """
    return TOOLS
