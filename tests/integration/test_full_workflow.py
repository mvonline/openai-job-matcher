"""Integration test for full workflow: Extract → Search → Match."""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from agents.data_extractor import create_data_extractor_agent
from agents.job_searcher import create_job_searcher_agent
from agents.job_matcher import create_job_matcher_agent
from agents.tasks import (
    create_data_extraction_task,
    create_job_search_task,
    create_job_matching_task
)
from crewai import Crew

# Load environment variables
load_dotenv()


def test_full_workflow():
    """Test all 3 agents: Extract → Search → Match."""
    # Initialize LLM
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7,
        api_key=os.getenv("OPENAI_API_KEY")
    )

    print("=" * 60)
    print("Testing All 3 Agents: Extract → Search → Match")
    print("=" * 60)

    # Create agents
    print("\n📋 Creating agents...")
    data_extractor = create_data_extractor_agent(llm)
    job_searcher = create_job_searcher_agent(llm)
    job_matcher = create_job_matcher_agent(llm)

    # Create tasks
    print("📝 Creating tasks...")

    # Task 1: Extract data from CV and conditions
    extraction_task = create_data_extraction_task(
        agent=data_extractor,
        cv_path="data/CV.pdf",
        conditions_path="data/conditions.txt"
    )

    # Task 2: Search for jobs
    job_search_task = create_job_search_task(
        agent=job_searcher,
        candidate_data="{{extraction_task.output}}"
    )
    job_search_task.context = [extraction_task]

    # Task 3: Match jobs with candidate
    job_matching_task = create_job_matching_task(
        agent=job_matcher,
        candidate_data="{{extraction_task.output}}",
        jobs_data="{{job_search_task.output}}"
    )
    job_matching_task.context = [extraction_task, job_search_task]

    # Create crew
    crew = Crew(
        agents=[data_extractor, job_searcher, job_matcher],
        tasks=[extraction_task, job_search_task, job_matching_task],
        verbose=True
    )

    # Execute
    print("\n🚀 Starting full workflow...\n")
    result = crew.kickoff()

    print("\n" + "=" * 60)
    print("MATCHED JOBS:")
    print("=" * 60)
    print(result)

    assert result is not None, "Full workflow should return results"
    return result


if __name__ == "__main__":
    test_full_workflow()
