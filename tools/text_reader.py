from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import os


class TextReaderInput(BaseModel):
    """Input schema for TextReaderTool."""
    file_path: str = Field(..., description="Path to the text file to read")


class TextReaderTool(BaseTool):
    name: str = "Text File Reader"
    description: str = (
        "Reads and extracts content from text files. "
        "Useful for reading job conditions and preferences."
    )
    args_schema: Type[BaseModel] = TextReaderInput

    def _run(self, file_path: str) -> str:
        """
        Read a text file and return its content.
        
        Args:
            file_path: Path to the text file
            
        Returns:
            Content of the text file
        """
        try:
            # Check if file exists
            if not os.path.exists(file_path):
                return f"Error: File not found at {file_path}"
            
            # Read the file
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
            
            return content
                
        except Exception as e:
            return f"Error reading text file: {str(e)}"