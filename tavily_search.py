#!/usr/bin/env python3
"""
Tavily Search - A simple script to search using Tavily API
"""

import os
from typing import List
from dataclasses import dataclass
from dotenv import load_dotenv
from tavily import TavilyClient

@dataclass
class ResearchSummary:
    title: str
    key_points: List[str]
    sources: List[str]
    body: str

def search_tavily(query: str, max_results: int = 5) -> ResearchSummary:
    """
    Search using Tavily API and return structured ResearchSummary.
    This is a reusable function that can be imported by other modules.
    
    Args:
        query: The search query string
        max_results: Maximum number of results to return (default: 5)
    
    Returns:
        ResearchSummary object with title, key_points, sources, and body
    """
    # Load environment variables
    load_dotenv()
    
    # Get API key from environment
    api_key = os.getenv('TAVILY_API_KEY')
    
    if not api_key:
        raise ValueError("TAVILY_API_KEY not found in .env file")
    
    # Initialize Tavily client
    client = TavilyClient(api_key=api_key)
    
    # Perform search
    response = client.search(query=query, max_results=max_results)
    
    # Create and return ResearchSummary
    return create_research_summary(query, response)

def main():
    """
    Main function for running the script interactively from command line.
    """
    # Load environment variables from .env file
    load_dotenv()
    
    print("=" * 50)
    print("Tavily Search Tool")
    print("=" * 50)
    
    # Get user input
    query = input("\nEnter your search query: ").strip()
    
    if not query:
        print("Error: Search query cannot be empty")
        return
    
    print(f"\nSearching for: '{query}'...")
    print("-" * 50)
    
    try:
        # Use the reusable search function
        summary = search_tavily(query)
        
        # Display structured results
        print("\n" + "=" * 50)
        print(f"TITLE: {summary.title}")
        print("=" * 50)
        
        print("\nKEY POINTS:")
        for idx, point in enumerate(summary.key_points, 1):
            print(f"  {idx}. {point}")
        
        print("\n" + "-" * 50)
        print("BODY:")
        print("-" * 50)
        print(summary.body)
        
        print("\n" + "-" * 50)
        print("SOURCES:")
        print("-" * 50)
        for idx, source in enumerate(summary.sources, 1):
            print(f"  {idx}. {source}")
        print("=" * 50)
            
    except Exception as e:
        print(f"Error performing search: {e}")

def create_research_summary(query: str, response: dict) -> ResearchSummary:
    """
    Convert Tavily API response into a ResearchSummary structure
    """
    # Extract title from query
    title = f"Research Summary: {query}"
    
    # Extract key points from results
    key_points = []
    sources = []
    body_parts = []
    
    for result in response.get('results', []):
        # Add URL to sources
        url = result.get('url', '')
        if url:
            sources.append(url)
        
        # Extract content for key points and body
        content = result.get('content', '')
        title_text = result.get('title', '')
        
        if title_text:
            key_points.append(title_text)
        
        if content:
            body_parts.append(f"• {content}")
    
    # Limit key points to top 5
    key_points = key_points[:5]
    
    # Create body from answer if available, otherwise from content
    if 'answer' in response and response['answer']:
        body = response['answer']
    else:
        body = "\n\n".join(body_parts)
    
    return ResearchSummary(
        title=title,
        key_points=key_points,
        sources=sources,
        body=body
    )

if __name__ == "__main__":
    main()
