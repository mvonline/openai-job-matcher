from crewai import Agent
from tools.job_scraper import JobScraperTool
from tools.url_tracker import URLTrackerTool


def create_job_matcher_agent(llm):
    """
    Creates the Job Matcher Agent.
    
    This agent is responsible for:
    1. Reading job descriptions from URLs
    2. Comparing them with candidate's CV and conditions
    3. Scoring the match (0-100)
    4. Determining if candidate should apply
    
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
        role="Job-Candidate Compatibility Analyst",
        goal="Analyze job descriptions and accurately score how well they match the candidate's profile and preferences",
        backstory="""You are an expert recruiter and career advisor with deep experience in 
        matching candidates to job opportunities. You understand:
        
        - Technical skill requirements and how they map to candidate experience
        - The importance of location, salary, and work mode preferences
        - How to identify deal-breakers vs nice-to-haves
        - Red flags in job descriptions
        - How to spot jobs that are truly good matches vs superficial matches
        
        You are thorough and analytical. You don't just look at keywords - you understand 
        the context, seniority level, and whether the candidate would actually be happy 
        and successful in the role. You provide honest, accurate assessments.
        
        Your scoring is fair:
        - 90-100: Excellent match, highly recommended
        - 70-89: Good match, worth applying
        - 50-69: Moderate match, consider carefully
        - Below 50: Poor match, not recommended""",
        tools=[job_scraper, url_tracker],
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
    
    return agent