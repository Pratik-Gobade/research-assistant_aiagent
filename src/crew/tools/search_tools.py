from typing import Type
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
import requests
import streamlit as st
import time
from bs4 import BeautifulSoup

class EXASearchToolSchema(BaseModel):
    query: str = Field(..., description="The search query to find relevant information")
    num_results: int = Field(default=10, description="Number of results to return")

class EXASearchTool(BaseTool):
    name: str = "EXA Advanced Search"
    description: str = "Advanced search tool using EXA API for finding high-quality, recent information"
    args_schema: Type[BaseModel] = EXASearchToolSchema
    
    def _run(self, query: str, num_results: int = 10):
        """Execute EXA search with advanced parameters."""
        headers = {
            "accept": "application/json",
            "content-type": "application/json",
            "x-api-key": st.secrets["EXA_API_KEY"]
        }
        
        search_payload = {
            "query": query,
            "type": "neural",
            "useAutoprompt": True,
            "numResults": num_results,
            "contents": {
                "text": True,
                "highlights": True,
                "summary": True
            },
            "startPublishedDate": "2024-01-01T00:00:00.000Z"
        }
        
        try:
            response = requests.post(
                "https://api.exa.ai/search",
                json=search_payload,
                headers=headers
            )
            response.raise_for_status()
            
            data = response.json()
            results = []
            
            for result in data.get("results", []):
                results.append({
                    "title": result.get("title", ""),
                    "url": result.get("url", ""),
                    "summary": result.get("summary", ""),
                    "published_date": result.get("publishedDate", ""),
                    "highlights": result.get("highlights", [])
                })
            
            return {
                "query": query,
                "results_count": len(results),
                "results": results
            }
            
        except Exception as e:
            return f"Search error: {str(e)}"

class WebScrapingToolSchema(BaseModel):
    url: str = Field(..., description="URL to scrape for content")
    max_chars: int = Field(default=5000, description="Maximum characters to extract")

class WebScrapingTool(BaseTool):
    name: str = "Web Content Scraper"
    description: str = "Extract and clean content from web pages for analysis"
    args_schema: Type[BaseModel] = WebScrapingToolSchema
    
    def _run(self, url: str, max_chars: int = 5000):
        """Scrape and clean web page content."""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style", "nav", "footer", "header"]):
                script.decompose()
            
            # Extract text content
            text = soup.get_text()
            
            # Clean up text
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = ' '.join(chunk for chunk in chunks if chunk)
            
            # Limit text length
            if len(text) > max_chars:
                text = text[:max_chars] + "..."
            
            return {
                "url": url,
                "title": soup.title.string if soup.title else "No title",
                "content": text,
                "content_length": len(text)
            }
            
        except Exception as e:
            return f"Scraping error for {url}: {str(e)}"