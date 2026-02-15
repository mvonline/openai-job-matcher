from crewai import Task
from datetime import datetime



def create_data_extraction_task(agent, cv_path="data/CV.pdf", conditions_path="data/conditions.txt"):
    """
    Creates a task for the Data Extractor Agent.
    
    Args:
        agent: The data extractor agent
        cv_path: Path to CV file
        conditions_path: Path to conditions file
        
    Returns:
        Task instance
    """
    
    task = Task(
        description=f"""
        Extract and structure information from the candidate's CV and job search conditions.
        
        Steps:
        1. Read the CV from: {cv_path}
        2. Read the job search conditions from: {conditions_path}
        3. Extract the following from CV:
           - Name
           - Current role/title
           - Years of experience
           - Key skills (technical and soft skills)
           - Education
           - Notable achievements
           - Industries worked in
        
        4. Extract the following from conditions:
           - Desired role
           - Minimum salary
           - Location preferences
           - Work mode (remote/hybrid/onsite)
           - Visa sponsorship needs
           - Industry preferences
           - Company size preferences
           - Other requirements
        
        5. Structure this information in a clear, organized format
        
        Output should be a comprehensive summary that will be used to search for relevant jobs.
        """,
        agent=agent,
        expected_output="""A structured summary containing:
        - Candidate Profile (from CV)
        - Job Search Criteria (from conditions)
        - Key matching points for job search"""
    )
    
    return task


def create_job_search_task(agent, candidate_data):
    """
    Creates a task for the Job Search Agent to suggest job URLs using LLM knowledge.
    
    Args:
        agent: The job searcher agent
        candidate_data: Output from the data extraction task
        
    Returns:
        Task instance
    """
    
    task = Task(
        description=f"""
        Based on the candidate's profile, use your knowledge to suggest relevant job posting URLs.
        
        CANDIDATE DATA:
        {candidate_data}
        
        YOUR TASK:
        
        1. ANALYZE the candidate's profile:
           - What is their desired role?
           - Which city/country are they targeting?
           - What industry/field?
           - Do they need visa sponsorship?
           - Remote/hybrid/onsite preference?
        
        2. GENERATE 10-15 relevant job URLs using your knowledge:
        
           A) JOB BOARD SEARCH URLS:
              - LinkedIn: https://www.linkedin.com/jobs/search/?keywords=[ROLE]&location=[CITY]
              - Indeed: https://www.indeed.com/jobs?q=[ROLE]&l=[CITY]
              - Add filters for remote, visa sponsorship if needed
           
           B) MAJOR COMPANIES in that city/industry:
              - Identify 5-7 well-known companies that hire for this role
              - Generate their career page URLs
              - Examples: 
                * https://careers.google.com/jobs/results/
                * https://www.apple.com/careers/search
                * https://jobs.netflix.com/
                * [company-name].com/careers
           
           C) TECH-SPECIFIC JOB BOARDS (if relevant):
              - Stack Overflow Jobs
              - AngelList (for startups)
              - Tech-specific boards
        
        3. For EACH URL you generate:
           a. First check: use URL Tracker tool with action='check' and the URL
           b. If response contains "NEW":
              - Use Job Scraper tool to fetch the page content
              - Briefly analyze if there are relevant jobs
              - Use URL Tracker with action='add' to mark as processed
           c. If response contains "PROCESSED":
              - Skip this URL, mention it was already checked
        
        4. RETURN a structured list with:
           - The URL
           - Type (LinkedIn/Indeed/Company/etc)
           - What was found (job titles or "no specific jobs found")
           - Match relevance
           - Status (NEW or ALREADY_PROCESSED)
        
        IMPORTANT:
        - Use your knowledge of the job market, don't invent URLs
        - Focus on realistic, commonly-used job posting sites
        - LinkedIn and Indeed URLs should have proper search parameters
        - For companies, use standard career page patterns
        - Check each URL with the tracker before scraping
        - Only scrape NEW URLs
        
        EXAMPLE OUTPUT FORMAT:
        
        1. LinkedIn Search
           URL: https://www.linkedin.com/jobs/search/?keywords=Senior%20Python%20Developer&location=Berlin
           Status: NEW - Scraped
           Found: Multiple Python developer positions
           Match: High - Matches role and location
        
        2. Company: Zalando
           URL: https://jobs.zalando.com/
           Status: ALREADY_PROCESSED
           Note: Already checked on previous run
        
        ... continue for 10-15 URLs
        """,
        agent=agent,
        expected_output="""A structured list of 10-15 job sources with:

        For each URL:
        - Source name (LinkedIn/Indeed/Company name)
        - URL
        - Status (NEW - scraped, or ALREADY_PROCESSED)
        - Brief description of what was found
        - Relevance to candidate
        
        Summary:
        - Total URLs checked: X
        - New URLs processed: Y
        - Already processed: Z
        - Relevant opportunities found: [brief overview]"""
    )
    
    return task

def create_job_matching_task(agent, candidate_data, job_urls):
    """
    Creates a task for the Job Matcher Agent.
    
    Args:
        agent: The job matcher agent
        candidate_data: CV and conditions from extraction task
        job_urls: List of job URLs from search task
        
    Returns:
        Task instance
    """
    
    task = Task(
        description=f"""
        Analyze job postings and score how well they match the candidate's profile.
        
        CANDIDATE DATA:
        {candidate_data}
        
        JOB URLS TO ANALYZE:
        {job_urls}
        
        YOUR TASK:
        
        For EACH job URL provided:
        
        1. FETCH THE JOB DESCRIPTION:
           - Use the Job Scraper tool to get the full job posting content
        
        2. ANALYZE THE MATCH by comparing:
           
           A) MUST-HAVE CRITERIA (Deal breakers):
              - Location match (or remote option if candidate wants remote)
              - Visa sponsorship (if candidate requires it)
              - Seniority level (don't suggest junior roles to senior candidates)
           
           B) TECHNICAL MATCH:
              - Required skills vs candidate's skills
              - Years of experience required vs candidate's experience
              - Technology stack match
              - Industry experience if mentioned
           
           C) PREFERENCES:
              - Salary range (if mentioned) vs candidate's minimum
              - Work mode (remote/hybrid/onsite) vs preference
              - Company size/type vs preference
              - Role responsibilities vs candidate's interests
        
        3. CALCULATE MATCH SCORE (0-100):
           
           Scoring Guidelines:
           - Start with 50 points (base)
           
           ADD points for:
           + 20 points: All must-have criteria met
           + 15 points: Technical skills strong match (70%+ overlap)
           + 10 points: Experience level perfect match
           + 5 points: Salary meets or exceeds minimum (if mentioned)
           + 5 points: Work mode matches preference
           + 5 points: Industry/domain match
           
           SUBTRACT points for:
           - 30 points: Missing must-have criteria (location/visa/etc)
           - 20 points: Significantly under-qualified or over-qualified
           - 10 points: Poor technical skills match (<30% overlap)
           - 5 points: Salary below minimum (if mentioned)
        
        4. WRITE ANALYSIS for each job:
           - Job title and company
           - Match score (0-100)
           - Key strengths of the match
           - Potential concerns or gaps
           - Recommendation (Apply / Consider / Skip)
        
        5. RETURN results in structured format
        
        IMPORTANT:
        - Be honest and realistic in scoring
        - Consider both hard requirements and cultural fit
        - Highlight any red flags
        - Only recommend (score >70) if genuinely good match
        - Provide specific reasoning for each score
        """,
        agent=agent,
        expected_output="""A detailed analysis of each job with:

        For EACH job analyzed:
        
        Job #1:
        - Title: [Job Title]
        - Company: [Company Name]
        - URL: [Job URL]
        - Match Score: [0-100]/100
        - Analysis:
          * Strengths: [What matches well]
          * Concerns: [What doesn't match or is unclear]
          * Must-haves status: [All met / Missing X]
          * Technical fit: [Percentage of skills match]
        - Recommendation: [APPLY / CONSIDER / SKIP]
        - Reasoning: [1-2 sentence explanation of score]
        
        ---
        
        SUMMARY:
        - Total jobs analyzed: X
        - Jobs scoring >70 (recommended): Y
        - Jobs scoring 50-70 (consider): Z
        - Jobs scoring <50 (skip): W
        
        TOP 3 RECOMMENDATIONS:
        [List the 3 highest-scoring jobs with brief explanation]"""
    )
    
    return task


def create_cover_letter_task(agent, candidate_data, job_analysis):
    """
    Creates a task for the Cover Letter Generator Agent.
    
    Args:
        agent: The cover letter generator agent
        candidate_data: CV and conditions from extraction task
        job_analysis: Job matching results from matching task
        
    Returns:
        Task instance
    """
    
    task = Task(
        description=f"""
        Generate tailored cover letters for jobs that scored 70 or above.
        
        CANDIDATE DATA:
        {candidate_data}
        
        JOB ANALYSIS RESULTS:
        {job_analysis}
        
        YOUR TASK:
        
        1. IDENTIFY HIGH-SCORING JOBS:
           - Look through the job analysis results
           - Find all jobs with score >= 70
           - These are the jobs we'll create cover letters for
        
        2. FOR EACH HIGH-SCORING JOB, create a tailored cover letter:
        
           STRUCTURE:
           - Opening paragraph: Express interest, mention how you found it
           - Body paragraph 1: Highlight 2-3 most relevant experiences/skills
           - Body paragraph 2: Show enthusiasm for company/role, mention culture fit
           - Closing: Call to action, availability for interview
        
           GUIDELINES:
           - Length: 250-350 words (3-4 paragraphs)
           - Tone: Professional but personable
           - Specificity: Reference actual skills from CV and requirements from job
           - Authenticity: Sound human, not robotic
           - Customization: Each letter should be unique to that job
        
        3. FORMAT each cover letter:
```
           [Candidate Name]
           [Candidate Email/Contact - from CV if available]
           [Date]
           
           [Company Name]
           [Job Title]
           
           Dear Hiring Manager,
           
           [Cover letter content]
           
           Best regards,
           [Candidate Name]
           
           ---
           
           JOB DETAILS:
           - Position: [Job Title]
           - Company: [Company Name]
           - Match Score: [Score]/100
           - Job URL: [URL]
```
        
        4. SAVE each cover letter:
           - Filename format: jobtitle_company_YYYY-MM-DD.txt
           - Save to: outputs/cover_letters/
           - Example: senior_python_developer_techcorp_2024-02-15.txt
           - Replace spaces with underscores
           - Make lowercase for consistency
        
        5. RETURN a summary of what was created
        
        IMPORTANT:
        - Only create letters for jobs scoring >= 70
        - Make each letter genuinely unique and specific
        - Include the job URL in each file
        - Use proper file naming convention
        - Create the outputs/cover_letters/ directory if it doesn't exist
        """,
        agent=agent,
        expected_output="""A summary report:

        COVER LETTERS GENERATED:
        
        1. File: senior_python_developer_techcorp_2024-02-15.txt
           Job: Senior Python Developer at TechCorp
           Score: 85/100
           Status: ✓ Created and saved
        
        2. File: backend_engineer_startup_2024-02-15.txt
           Job: Backend Engineer at Startup
           Score: 78/100
           Status: ✓ Created and saved
        
        ---
        
        SUMMARY:
        - Jobs scoring >=70: X
        - Cover letters created: Y
        - Saved to: outputs/cover_letters/
        
        NEXT STEPS:
        - Review cover letters in outputs/cover_letters/
        - Customize further if needed
        - Submit applications via job URLs provided in each file"""
    )
    
    return task
