#!/usr/bin/env python3
"""Test the updated langgraph agent with Query Agent"""

from langgraph_agent import run_agent

# Test with a complex user question
query = "Tell me about the latest developments in artificial intelligence"

print("Testing LangGraph Agent with Query Agent\n")
run_agent(query)
