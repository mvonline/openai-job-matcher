from crewai import Agent
from tools.pdf_reader import PDFReaderTool
from tools.text_reader import TextReaderTool


def create_data_extractor_agent(llm):
    """
    Creates the Data Extractor Agent.
    
    This agent is responsible for:
    1. Reading the CV (PDF)
    2. Reading job search conditions (TXT)
    3. Extracting and structuring relevant information
    
    Args:
        llm: The language model to use (OpenAI GPT-4o-mini)
        
    Returns:
        Agent instance
    """
    
    # Initialize tools
    pdf_reader = PDFReaderTool()
    text_reader = TextReaderTool()
    
    # Create the agent
    agent = Agent(
        role="CV and Conditions Analyst",
        goal="Extract and structure information from CV and job search conditions to help find relevant job opportunities",
        backstory="""You are an expert at analyzing resumes and job search requirements. 
        You have years of experience in recruitment and understand what information is crucial 
        for matching candidates with jobs. You are meticulous and thorough, ensuring no 
        important detail is missed.""",
        tools=[pdf_reader, text_reader],
        llm=llm,
        verbose=True,  # Shows agent's thinking process
        allow_delegation=False  # This agent works independently
    )
    
    return agent