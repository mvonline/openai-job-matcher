from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
from playwright.sync_api import sync_playwright


class JobScraperInput(BaseModel):
    """Input schema for JobScraperTool."""
    url: str = Field(..., description="URL of the job posting to scrape")


class JobScraperTool(BaseTool):
    name: str = "Job Scraper"
    description: str = (
        "Scrapes job description and details from a job posting URL using Playwright. "
        "Handles JavaScript-heavy sites. Extracts job title, company, description, requirements, etc."
    )
    args_schema: Type[BaseModel] = JobScraperInput

    def _run(self, url: str) -> str:
        """
        Scrape job details from a URL using Playwright.
        
        Args:
            url: URL of the job posting
            
        Returns:
            Job description and details
        """
        try:
            with sync_playwright() as p:
                # Launch browser (headless mode)
                browser = p.chromium.launch(headless=True)
                
                # Create a new page
                page = browser.new_page()
                
                # Set viewport and user agent
                page.set_viewport_size({"width": 1920, "height": 1080})
                
                # Navigate to the URL
                print(f"Scraping: {url}")
                page.goto(url, wait_until="networkidle", timeout=30000)
                
                # Wait a bit for dynamic content to load
                page.wait_for_timeout(2000)
                
                # Extract all text content
                text_content = page.inner_text('body')
                
                # Try to find specific job-related elements
                job_title = ""
                company_name = ""
                
                try:
                    title_selectors = ['h1', '[data-test="job-title"]', '.job-title', '[class*="title"]']
                    for selector in title_selectors:
                        try:
                            job_title = page.locator(selector).first.inner_text()
                            if job_title:
                                break
                        except:
                            continue
                except:
                    pass
                
                try:
                    company_selectors = ['[data-test="company-name"]', '.company-name', '[class*="company"]']
                    for selector in company_selectors:
                        try:
                            company_name = page.locator(selector).first.inner_text()
                            if company_name:
                                break
                        except:
                            continue
                except:
                    pass
                
                # Close browser
                browser.close()
                
                # Format the output
                result = f"""
Job URL: {url}
{'='*60}
"""
                
                if job_title:
                    result += f"\nJob Title: {job_title}"
                if company_name:
                    result += f"\nCompany: {company_name}"
                
                result += f"\n\n{'='*60}\nFull Content:\n{'='*60}\n\n"
                
                # Limit text length
                if len(text_content) > 5000:
                    text_content = text_content[:5000] + "\n... (truncated for length)"
                
                result += text_content
                
                return result
                
        except Exception as e:
            return f"Error scraping job from {url}: {str(e)}"