"""Integration test for job searcher agent."""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from agents.data_extractor import create_data_extractor_agent
from agents.job_searcher import create_job_searcher_agent
from agents.tasks import create_data_extraction_task, create_job_search_task
from crewai import Crew

# Load environment variables
load_dotenv()


def test_job_searcher_with_llm():
    """Test job search with LLM-generated URLs."""
    # Initialize LLM
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7,
        api_key=os.getenv("OPENAI_API_KEY")
    )

    print("=" * 60)
    print("Testing Job Search with LLM-Generated URLs")
    print("=" * 60)

    # Create agents
    data_extractor = create_data_extractor_agent(llm)
    job_searcher = create_job_searcher_agent(llm)

    # Create tasks
    extraction_task = create_data_extraction_task(
        agent=data_extractor,
        cv_path="data/CV.pdf",
        conditions_path="data/conditions.txt"
    )

    job_search_task = create_job_search_task(
        agent=job_searcher,
        candidate_data="{{extraction_task.output}}"
    )

    # Link tasks
    job_search_task.context = [extraction_task]

    # Create crew
    crew = Crew(
        agents=[data_extractor, job_searcher],
        tasks=[extraction_task, job_search_task],
        verbose=True
    )

    # Execute!
    print("\n🚀 Starting job search with LLM...\n")
    result = crew.kickoff()

    print("\n" + "=" * 60)
    print("SEARCH RESULT:")
    print("=" * 60)
    print(result)

    assert result is not None, "Job search should return results"
    return result


if __name__ == "__main__":
    test_job_searcher_with_llm()
