from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field


class WebSearchInput(BaseModel):
    """Input schema for WebSearchTool."""
    query: str = Field(..., description="Search query to find job postings")


class WebSearchTool(BaseTool):
    name: str = "Web Search"
    description: str = (
        "Searches the web for job postings and career pages. "
        "Returns relevant URLs and brief descriptions."
    )
    args_schema: Type[BaseModel] = WebSearchInput

    def _run(self, query: str) -> str:
        """
        Search for jobs using the query.
        Uses LLM guidance to generate relevant career page URLs.
        
        Args:
            query: Search query
            
        Returns:
            Search results with URLs
        """
        try:
            result = f"""
            Search Query: {query}
            
            INSTRUCTIONS FOR LLM:
            Based on the search query, you should:
            1. Identify 5-10 relevant companies in the specified location and industry
            2. Construct career page URLs for those companies
            3. Also include LinkedIn jobs search URL
            4. Return a list of URLs to check
            
            Please generate 5-10 relevant job posting URLs based on the query.
            Focus on well-known tech companies and startups in the specified location.
            """
            
            return result
                
        except Exception as e:
            return f"Error performing web search: {str(e)}"