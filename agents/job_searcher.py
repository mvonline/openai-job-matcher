from crewai import Agent
from tools.job_scraper import JobScraperTool
from tools.url_tracker import URLTrackerTool


def create_job_searcher_agent(llm):
    """
    Creates the Job Search Agent that uses LLM knowledge to suggest job URLs.
    
    This agent is responsible for:
    1. Using LLM's knowledge of companies and job boards
    2. Generating relevant job search URLs
    3. Scraping job descriptions from those URLs
    4. Tracking processed URLs
    
    Args:
        llm: The language model to use
        
    Returns:
        Agent instance
    """
    
    # Initialize tools
    job_scraper = JobScraperTool()
    url_tracker = URLTrackerTool()
    
    # Create the agent
    agent = Agent(
        role="Job Discovery Specialist",
        goal="Use your knowledge to identify and suggest relevant job posting URLs based on the candidate's profile",
        backstory="""You are an expert in the tech job market with extensive knowledge of:
        - Major tech companies and startups in different cities
        - Common job board URLs and search patterns
        - How to construct LinkedIn job search URLs with proper filters
        - Indeed, Glassdoor, and other job board URL structures
        - Company career page URL patterns
        
        You understand that:
        - LinkedIn jobs: linkedin.com/jobs/search/?keywords=ROLE&location=CITY
        - Indeed: indeed.com/jobs?q=ROLE&l=CITY
        - Companies usually post at: company.com/careers, company.com/jobs, or jobs.company.com
        
        You can intelligently suggest 10-15 URLs where relevant jobs are likely to be posted
        based on the candidate's industry, role, and location.""",
        tools=[job_scraper, url_tracker],
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
    
    return agent