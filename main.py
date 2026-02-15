import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from agents.data_extractor import create_data_extractor_agent
from agents.job_searcher import create_job_searcher_agent
from agents.job_matcher import create_job_matcher_agent
from agents.cover_letter_generator import create_cover_letter_generator_agent
from agents.tasks import (
    create_data_extraction_task,
    create_job_search_task,
    create_job_matching_task,
    create_cover_letter_task
)
from crewai import Crew
from datetime import datetime

# Load environment variables
load_dotenv()


def main():
    """Main function to run the complete job search automation workflow."""
    
    print("=" * 70)
    print("🤖 AI JOB APPLICATION ASSISTANT")
    print("=" * 70)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    # Initialize LLM
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7,
        api_key=os.getenv("OPENAI_API_KEY")
    )
    
    # Create output directories if they don't exist
    os.makedirs("outputs/cover_letters", exist_ok=True)
    os.makedirs("data", exist_ok=True)
    
    # Create all agents
    print("👥 Creating AI agents...")
    data_extractor = create_data_extractor_agent(llm)
    job_searcher = create_job_searcher_agent(llm)
    job_matcher = create_job_matcher_agent(llm)
    cover_letter_generator = create_cover_letter_generator_agent(llm)
    print("✓ All agents created\n")
    
    # Create all tasks
    print("📝 Creating tasks...")
    
    # Task 1: Extract candidate data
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
    
    # Task 3: Match and score jobs
    job_matching_task = create_job_matching_task(
        agent=job_matcher,
        candidate_data="{{extraction_task.output}}",
        job_urls="{{job_search_task.output}}"
    )
    job_matching_task.context = [extraction_task, job_search_task]
    
    # Task 4: Generate cover letters for high-scoring jobs
    cover_letter_task = create_cover_letter_task(
        agent=cover_letter_generator,
        candidate_data="{{extraction_task.output}}",
        job_analysis="{{job_matching_task.output}}"
    )
    cover_letter_task.context = [extraction_task, job_matching_task]
    
    print("✓ All tasks created\n")
    
    # Create crew with all agents and tasks
    print("🚀 Assembling crew...")
    crew = Crew(
        agents=[data_extractor, job_searcher, job_matcher, cover_letter_generator],
        tasks=[extraction_task, job_search_task, job_matching_task, cover_letter_task],
        verbose=True
    )
    print("✓ Crew assembled\n")
    
    # Execute the workflow
    print("🎬 Starting job search automation workflow...")
    print("This may take several minutes...\n")
    print("-" * 70)
    
    try:
        result = crew.kickoff()
        
        print("\n" + "=" * 70)
        print("✅ WORKFLOW COMPLETED SUCCESSFULLY!")
        print("=" * 70)
        print(result)
        
        # Save final report
        report_file = f"outputs/job_search_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write("AI JOB APPLICATION ASSISTANT - REPORT\n")
            f.write("=" * 70 + "\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(str(result))
        
        print(f"\n📄 Full report saved to: {report_file}")
        print(f"📁 Cover letters saved to: outputs/cover_letters/")
        print(f"\n✨ Done! Check the outputs folder for your personalized cover letters.")
        
    except Exception as e:
        print(f"\n❌ Error occurred: {str(e)}")
        print("Please check your configuration and try again.")
    
    print(f"\nCompleted at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    main()