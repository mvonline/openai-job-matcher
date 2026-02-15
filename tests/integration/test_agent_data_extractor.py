"""Integration test for data extractor agent."""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from agents.data_extractor import create_data_extractor_agent
from agents.tasks import create_data_extraction_task
from crewai import Crew

# Load environment variables
load_dotenv()


def test_data_extractor_agent():
    """Test data extractor agent workflow."""
    # Initialize LLM
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7,
        api_key=os.getenv("OPENAI_API_KEY")
    )

    print("=" * 60)
    print("Testing Data Extractor Agent")
    print("=" * 60)

    # Create agent
    data_extractor = create_data_extractor_agent(llm)

    # Create task
    extraction_task = create_data_extraction_task(
        agent=data_extractor,
        cv_path="data/CV.pdf",
        conditions_path="data/conditions.txt"
    )

    # Create a crew with just this one agent
    crew = Crew(
        agents=[data_extractor],
        tasks=[extraction_task],
        verbose=True
    )

    # Execute!
    print("\n🚀 Starting extraction...\n")
    result = crew.kickoff()

    print("\n" + "=" * 60)
    print("RESULT:")
    print("=" * 60)
    print(result)

    assert result is not None, "Data extraction should return a result"
    return result


if __name__ == "__main__":
    test_data_extractor_agent()
