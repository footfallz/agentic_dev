#!/usr/bin/env python3
"""
Agents Module - Central registry for all agents
- Query Agent: Creates optimized search queries and uses tools
- Writer Agent: Converts research into blog articles (imported from writer.py)
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

# Import Writer Agent from its own module
from writer import create_writer_agent, WriterAgent

# Expose all agents and their factory functions
__all__ = ['QueryAgent', 'create_query_agent', 'WriterAgent', 'create_writer_agent']


class QueryAgent:
    """
    Agent that can create queries AND use search tools.
    Uses LLM with tool binding to intelligently search.
    """
    
    def __init__(self, tools=None):
        """
        Initialize the query agent with LLM and optional tools.
        
        Args:
            tools: List of LangChain tools to bind to the agent
        """
        load_dotenv()
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in .env file")
        
        self.llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0,
            api_key=api_key
        )
        
        # Bind tools if provided
        if tools:
            self.llm = self.llm.bind_tools(tools)
            self.has_tools = True
        else:
            self.has_tools = False
        
        self.system_prompt = """You are an intelligent search assistant.

When a user asks a question:
1. If you have the tavily_search_tool available, USE IT to find current information
2. Formulate a concise, effective search query (3-7 words focused on key terms)
3. Use the tool to get accurate, up-to-date information

Guidelines for search queries:
- Keep queries short and focused
- Use key terms that will get the best results
- Remove unnecessary words like "what is", "tell me about"
- Focus on the core topic

If you don't have tools, just create an optimized search query."""
    
    def create_query(self, user_input: str) -> str:
        """
        Create an optimized search query from user input.
        (Legacy method - for backward compatibility)
        
        Args:
            user_input: The user's question or request
            
        Returns:
            Optimized search query string
        """
        messages = [
            SystemMessage(content="""You are a search query optimizer.
Create a concise search query (3-7 words) from the user's question.
Return ONLY the search query, nothing else."""),
            HumanMessage(content=user_input)
        ]
        
        response = self.llm.invoke(messages)
        query = response.content.strip()
        
        print(f"🤖 Agent created query: '{query}'")
        return query
    
    def search(self, user_input: str):
        """
        Process user input and search using bound tools if available.
        
        Args:
            user_input: The user's question or request
            
        Returns:
            Agent's response (may include tool calls)
        """
        messages = [
            SystemMessage(content=self.system_prompt),
            HumanMessage(content=user_input)
        ]
        
        response = self.llm.invoke(messages)
        
        print(f"🤖 Agent responding...")
        
        # Check if the agent made tool calls
        if hasattr(response, 'tool_calls') and response.tool_calls:
            print(f"🔧 Agent using {len(response.tool_calls)} tool(s)")
        
        return response


def create_query_agent(tools=None):
    """
    Factory function to create a query agent.
    
    Args:
        tools: Optional list of tools to bind to the agent
    
    Returns:
        QueryAgent instance
    """
    return QueryAgent(tools=tools)


if __name__ == "__main__":
    # Test the query agent
    agent = create_query_agent()
    
    test_inputs = [
        "What is artificial intelligence?",
        "Tell me about the history of Python programming",
        "How does blockchain technology work?",
        "Latest news about SpaceX"
    ]
    
    print("🧪 Testing Query Agent\n" + "=" * 60)
    
    for user_input in test_inputs:
        print(f"\n📝 User: {user_input}")
        query = agent.create_query(user_input)
        print(f"🔍 Query: {query}")
