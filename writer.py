#!/usr/bin/env python3
"""
Writer Agent - Converts research into blog articles
"""

import os
from typing import List
from dataclasses import dataclass
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage


@dataclass
class BlogArticle:
    """Blog article structure with all components"""
    title: str
    introduction: str
    sections: List[str]
    conclusion: str
    references: List[str]


class WriterAgent:
    """
    Agent that converts research summaries into well-formatted blog articles.
    """
    
    def __init__(self):
        """Initialize the writer agent with LLM."""
        load_dotenv()
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in .env file")
        
        self.llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.7,  # More creative for writing
            api_key=api_key
        )
        
        self.system_prompt = """You are a professional blog writer.

Your task is to convert research summaries into engaging, well-structured blog articles.

Format your response as follows:
TITLE: [Engaging blog title]

INTRODUCTION:
[2-3 sentences introducing the topic]

SECTIONS:
## [Section 1 Title]
[Content for section 1]

## [Section 2 Title]
[Content for section 2]

## [Section 3 Title]
[Content for section 3]

CONCLUSION:
[2-3 sentences concluding the article]

REFERENCES:
[List the sources provided]

Guidelines:
- Make it engaging and easy to read
- Use clear headings
- Keep paragraphs concise
- Maintain factual accuracy from the research
- Add smooth transitions between sections"""
    
    def write_article(self, research_content: str) -> str:
        """
        Convert research content into a blog article.
        
        Args:
            research_content: The research summary or search results
            
        Returns:
            Formatted blog article as string
        """
        messages = [
            SystemMessage(content=self.system_prompt),
            HumanMessage(content=f"Convert this research into a blog article:\n\n{research_content}")
        ]
        
        response = self.llm.invoke(messages)
        print(f"✍️ Writer Agent created article")
        
        return response.content


def create_writer_agent():
    """
    Factory function to create a writer agent.
    
    Returns:
        WriterAgent instance
    """
    return WriterAgent()


if __name__ == "__main__":
    # Test the writer agent
    print("🧪 Testing Writer Agent\n" + "=" * 60)
    
    # Sample research content
    test_research = """Title: Research Summary: Artificial Intelligence

Key Points:
1. AI is transforming industries
2. Machine learning is a subset of AI
3. Deep learning uses neural networks
4. AI applications include healthcare, finance, and transportation
5. Ethical considerations are important

Summary:
Artificial Intelligence (AI) has become one of the most transformative technologies of the 21st century. 
It encompasses various techniques including machine learning, deep learning, and natural language processing.
AI systems are being deployed across multiple sectors, revolutionizing how we work and live.

Sources:
1. https://example.com/ai-overview
2. https://example.com/ml-basics
3. https://example.com/ai-ethics"""
    
    writer = create_writer_agent()
    article = writer.write_article(test_research)
    
    print("\n📰 Generated Article:")
    print("=" * 60)
    print(article)
    print("=" * 60)
