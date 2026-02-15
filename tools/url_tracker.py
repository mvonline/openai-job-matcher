from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import csv
import os
from datetime import datetime


class URLTrackerInput(BaseModel):
    """Input schema for URLTrackerTool."""
    action: str = Field(..., description="Action to perform: 'check' or 'add'")
    url: str = Field(..., description="URL to check or add")
    csv_path: str = Field(default="data/processed_urls.csv", description="Path to CSV file")


class URLTrackerTool(BaseTool):
    name: str = "URL Tracker"
    description: str = (
        "Tracks processed job URLs in a CSV file. "
        "Use 'check' to see if URL was already processed, "
        "or 'add' to mark a URL as processed."
    )
    args_schema: Type[BaseModel] = URLTrackerInput

    def _run(self, action: str, url: str, csv_path: str = "data/processed_urls.csv") -> str:
        """
        Check or add URLs to tracking CSV.
        
        Args:
            action: Either 'check' or 'add'
            url: The URL to check or add
            csv_path: Path to the CSV file
            
        Returns:
            Status message
        """
        try:
            # Create CSV file if it doesn't exist
            if not os.path.exists(csv_path):
                with open(csv_path, 'w', newline='', encoding='utf-8') as file:
                    writer = csv.writer(file)
                    writer.writerow(['url', 'processed_date', 'status'])
            
            if action == 'check':
                # Check if URL exists in CSV
                with open(csv_path, 'r', encoding='utf-8') as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        if row['url'] == url:
                            return f"PROCESSED: URL found, processed on {row['processed_date']}"
                return "NEW: URL not found in processed list"
            
            elif action == 'add':
                # Add URL to CSV
                with open(csv_path, 'a', newline='', encoding='utf-8') as file:
                    writer = csv.writer(file)
                    current_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    writer.writerow([url, current_date, 'completed'])
                return f"SUCCESS: URL added to processed list"
            
            else:
                return f"ERROR: Invalid action '{action}'. Use 'check' or 'add'"
                
        except Exception as e:
            return f"Error with URL tracker: {str(e)}"