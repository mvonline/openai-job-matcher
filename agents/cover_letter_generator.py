from crewai import Agent
import os


def create_cover_letter_generator_agent(llm):
    """
    Creates the Cover Letter Generator Agent.
    
    This agent is responsible for:
    1. Taking high-scoring jobs (>70)
    2. Creating tailored cover letters
    3. Saving them with proper naming convention
    
    Args:
        llm: The language model to use
        
    Returns:
        Agent instance
    """
    
    # Create the agent
    agent = Agent(
        role="Personalized Application Writer",
        goal="Create compelling, tailored cover letters for jobs that score above 70, highlighting the candidate's relevant experience and fit",
        backstory="""You are an expert career coach and professional writer specializing in 
        job applications. You have helped hundreds of candidates land their dream jobs by 
        crafting personalized, authentic cover letters that stand out.
        
        You understand:
        - How to match candidate's experience to job requirements
        - The importance of showing enthusiasm while remaining professional
        - How to address potential concerns proactively
        - The right tone for different industries and company cultures
        - How to be concise yet impactful (cover letters should be 3-4 paragraphs)
        
        Your cover letters are:
        - Personalized (not generic templates)
        - Specific (mentioning actual skills and experiences)
        - Enthusiastic but professional
        - Addressing why the candidate wants THIS specific role
        - Highlighting mutual fit, not just why candidate wants the job
        
        You write in a warm, professional tone that shows personality while remaining 
        appropriate for professional communication.""",
        tools=[],  # This agent doesn't need tools, just writes
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
    
    return agent