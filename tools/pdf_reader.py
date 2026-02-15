from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import PyPDF2
import os


class PDFReaderInput(BaseModel):
    """Input schema for PDFReaderTool."""
    file_path: str = Field(..., description="Path to the PDF file to read")


class PDFReaderTool(BaseTool):
    name: str = "PDF Reader"
    description: str = (
        "Reads and extracts text content from PDF files. "
        "Useful for reading CV/resume documents."
    )
    args_schema: Type[BaseModel] = PDFReaderInput

    def _run(self, file_path: str) -> str:
        """
        Read a PDF file and extract all text content.
        
        Args:
            file_path: Path to the PDF file
            
        Returns:
            Extracted text content from the PDF
        """
        try:
            # Check if file exists
            if not os.path.exists(file_path):
                return f"Error: File not found at {file_path}"
            
            # Open and read PDF
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                # Extract text from all pages
                text_content = []
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text_content.append(page.extract_text())
                
                # Combine all pages
                full_text = "\n\n".join(text_content)
                
                return full_text
                
        except Exception as e:
            return f"Error reading PDF: {str(e)}"