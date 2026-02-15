# 🤖 AI Job Search Agent

An intelligent multi-agent system powered by CrewAI that automates your job search process. The system reads your CV and preferences, searches for relevant jobs, scores them based on fit, and automatically generates tailored cover letters for the best matches.

## 🌟 Features

- **Automated CV Analysis**: Extracts key information from your PDF CV
- **Intelligent Job Discovery**: Uses LLM to suggest relevant job postings based on your profile
- **Smart Job Matching**: Scores each job (0-100) based on how well it matches your requirements
- **Personalized Cover Letters**: Automatically generates tailored cover letters for jobs scoring 70+
- **URL Tracking**: Avoids reprocessing the same job URLs
- **Scheduled Execution**: Run twice daily via cron to continuously find new opportunities

## 🏗️ Architecture

The system consists of 4 AI agents working together:

```
┌─────────────────────────────────────────────────────────────┐
│                     AI JOB SEARCH SYSTEM                     │
└─────────────────────────────────────────────────────────────┘

Agent 1: Data Extractor
├── Reads CV (PDF)
├── Reads conditions.txt
└── Extracts structured candidate profile
         │
         ▼
Agent 2: Job Searcher
├── Uses LLM to generate relevant job URLs
├── Checks URL tracker (avoid duplicates)
├── Scrapes job descriptions with Playwright
└── Returns list of job opportunities
         │
         ▼
Agent 3: Job Matcher
├── Analyzes each job description
├── Compares with candidate profile
├── Scores match (0-100)
└── Provides recommendations
         │
         ▼
Agent 4: Cover Letter Generator
├── Identifies jobs scoring ≥70
├── Creates personalized cover letters
└── Saves as: jobtitle_company_date.txt
```

## 📁 Project Structure

```
job-search-agent/
├── .env                          # API keys (not committed)
├── .gitignore
├── main.py                       # Main entry point
├── run_job_search.sh            # Cron job runner
├── requirements.txt
├── README.md
│
├── agents/
│   ├── __init__.py
│   ├── data_extractor.py        # Agent 1: CV & conditions analyzer
│   ├── job_searcher.py          # Agent 2: Job discovery
│   ├── job_matcher.py           # Agent 3: Job scoring
│   ├── cover_letter_generator.py # Agent 4: Cover letter writer
│   └── tasks.py                 # Task definitions for all agents
│
├── tools/
│   ├── __init__.py
│   ├── pdf_reader.py            # PDF extraction tool
│   ├── text_reader.py           # Text file reader
│   ├── url_tracker.py           # URL tracking (CSV)
│   └── job_scraper.py           # Playwright web scraper
│
├── data/
│   ├── CV.pdf                   # Your CV (you provide)
│   ├── conditions.txt           # Your job preferences (you provide)
│   └── processed_urls.csv       # Automatically generated
│
├── outputs/
│   ├── cover_letters/           # Generated cover letters
│   └── job_search_report_*.txt  # Full reports
│
└── logs/
    └── job_search.log           # Cron execution logs
```

## 🚀 Installation & Setup

### Prerequisites

- Python 3.10 or higher
- `uv` package manager (faster than pip)
- OpenAI API key (for GPT-4o-mini)

### Step 1: Install UV

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Step 2: Clone and Setup Project

```bash
# Create project directory
mkdir job-search-agent
cd job-search-agent

# Initialize UV and create virtual environment
uv init
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
uv pip install crewai crewai-tools
uv pip install openai
uv pip install langchain-openai
uv pip install python-dotenv
uv pip install pypdf2
uv pip install playwright
uv pip install beautifulsoup4
uv pip install requests

# Install Playwright browsers
playwright install chromium
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

Get your OpenAI API key from: https://platform.openai.com/api-keys

### Step 5: Prepare Your Data

#### Create `data/CV.pdf`
- Place your CV in PDF format in the `data/` folder

#### Create `data/conditions.txt`

```txt
DESIRED_ROLE: Senior Python Developer
MINIMUM_SALARY: 80000 USD
LOCATION: Berlin, Germany
WORK_MODE: remote
VISA_SPONSORSHIP: yes
EXPERIENCE_LEVEL: Senior
INDUSTRY: Tech
COMPANY_SIZE: Any
OTHER_PREFERENCES: AI/ML projects preferred, startup culture
```

## 🎯 Usage

### Run Once (Manual)

```bash
python main.py
```

### Setup Automated Runs (Cron - Twice Daily)

#### For Linux/macOS:

1. Create the runner script `run_job_search.sh`:

```bash
#!/bin/bash
cd /full/path/to/job-search-agent
source .venv/bin/activate
python main.py >> logs/job_search.log 2>&1
deactivate
```

2. Make it executable:

```bash
chmod +x run_job_search.sh
```

3. Create logs directory:

```bash
mkdir -p logs
```

4. Setup cron (runs at 9 AM and 6 PM daily):

```bash
crontab -e

# Add these lines:
0 9 * * * /full/path/to/job-search-agent/run_job_search.sh
0 18 * * * /full/path/to/job-search-agent/run_job_search.sh
```

#### For Windows:

1. Create `run_job_search.bat`:

```batch
@echo off
cd C:\full\path\to\job-search-agent
call .venv\Scripts\activate
python main.py >> logs\job_search.log 2>&1
deactivate
```

2. Use Windows Task Scheduler:
   - Open Task Scheduler
   - Create Basic Task
   - Set trigger: Daily at 9:00 AM (create another for 6:00 PM)
   - Action: Start a program → Select your `.bat` file
   - Finish

## 📊 Output

### Cover Letters

Generated cover letters are saved to `outputs/cover_letters/` with naming convention:

```
senior_python_developer_techcorp_2024-02-15.txt
backend_engineer_startup_2024-02-15.txt
```

Each file contains:
- Personalized cover letter
- Job details (title, company, URL)
- Match score

### Reports

Full reports saved to `outputs/` with timestamp:

```
job_search_report_20240215_090000.txt
```

Contains:
- All jobs analyzed
- Match scores
- Recommendations
- Summary statistics

### URL Tracking

`data/processed_urls.csv` tracks all processed job URLs to avoid duplicates:

```csv
url,processed_date,status
https://company.com/job1,2024-02-15 09:00:00,completed
https://company.com/job2,2024-02-15 09:05:00,completed
```

## 🛠️ How It Works

### Agent 1: Data Extractor
- **Tools**: PDF Reader, Text Reader
- **Task**: Extract structured information from CV and conditions
- **Output**: Candidate profile with skills, experience, preferences

### Agent 2: Job Searcher
- **Tools**: Job Scraper, URL Tracker
- **Task**: 
  - LLM generates relevant job URLs (LinkedIn, Indeed, company career pages)
  - Checks URL tracker to skip already-processed URLs
  - Scrapes job descriptions using Playwright
- **Output**: List of job URLs with descriptions

### Agent 3: Job Matcher
- **Tools**: Job Scraper
- **Task**:
  - Analyzes each job description
  - Compares requirements with candidate profile
  - Scores match (0-100) based on:
    - Technical skills match
    - Experience level
    - Location/remote compatibility
    - Salary alignment
    - Visa sponsorship (if needed)
- **Output**: Scored and ranked job opportunities

### Agent 4: Cover Letter Generator
- **Tools**: None (pure LLM generation)
- **Task**:
  - Identifies jobs scoring ≥70
  - Creates personalized cover letters
  - Saves to file with job details and URL
- **Output**: Tailored cover letters ready to send

## 🎛️ Customization

### Adjust Match Scoring

Edit `agents/tasks.py` in `create_job_matching_task()`:

```python
# Current scoring:
# - Start with 50 points (base)
# - +20: All must-haves met
# - +15: Technical skills match
# - +10: Experience level match
# - +5: Salary meets minimum
# - +5: Work mode matches
# - +5: Industry match
```

### Change Cover Letter Threshold

Edit `agents/tasks.py` in `create_cover_letter_task()`:

```python
# Current: score >= 70
# Change to: score >= 80 for stricter filtering
```

### Modify LLM Model

Edit `main.py`:

```python
llm = ChatOpenAI(
    model="gpt-4o-mini",  # or "gpt-4" for better quality
    temperature=0.7,      # 0.0 = deterministic, 1.0 = creative
)
```

### Adjust Cron Schedule

```bash
# Run 3 times a day (9 AM, 2 PM, 8 PM):
0 9 * * * /path/to/run_job_search.sh
0 14 * * * /path/to/run_job_search.sh
0 20 * * * /path/to/run_job_search.sh

# Run only on weekdays:
0 9 * * 1-5 /path/to/run_job_search.sh
0 18 * * 1-5 /path/to/run_job_search.sh
```

## 🧪 Testing Individual Agents

### Test Agent 1 (Data Extractor)
```bash
python test_agent_1.py
```

### Test Agents 1+2 (Extract + Search)
```bash
python test_agent_2.py
```

### Test Agents 1+2+3 (Extract + Search + Match)
```bash
python test_agent_3.py
```

### Test All Agents
```bash
python main.py
```

## 🔧 Troubleshooting

### Issue: "Module not found" errors
```bash
# Ensure virtual environment is activated
source .venv/bin/activate  # or .venv\Scripts\activate on Windows

# Reinstall dependencies
uv pip install -r requirements.txt
```

### Issue: Playwright errors
```bash
# Reinstall Playwright browsers
playwright install chromium
```

### Issue: OpenAI API errors
- Check `.env` file has correct `OPENAI_API_KEY`
- Verify API key is active: https://platform.openai.com/api-keys
- Check API quota/billing

### Issue: No jobs found
- Verify `conditions.txt` has realistic criteria
- Check that URLs in search results are accessible
- Some sites may block automated scraping (normal)

### Issue: Cover letters not generating
- Ensure jobs scored ≥70 in matching phase
- Check `outputs/cover_letters/` directory exists and is writable
- Review matching scores in reports

## 💰 Cost Estimation

Using GPT-4o-mini (very cost-effective):

- **Per run**: ~$0.05 - $0.15 USD
  - Data extraction: ~$0.01
  - Job search: ~$0.02
  - Job matching (10 jobs): ~$0.05
  - Cover letters (3-5 letters): ~$0.05

- **Monthly cost** (twice daily): ~$3-9 USD
- **Alternative**: Use GPT-4 for higher quality (~$15-30/month)

## 🔐 Security & Privacy

- **API Keys**: Never commit `.env` file to Git
- **Personal Data**: Your CV and conditions stay local
- **URL Tracking**: Only stores job URLs, no personal data sent to external services
- **Cover Letters**: Stored locally in `outputs/cover_letters/`

## 📝 Best Practices

1. **Keep CV Updated**: Regularly update `data/CV.pdf` as you gain experience
2. **Refine Conditions**: Adjust `data/conditions.txt` as job market changes
3. **Review Regularly**: Check `outputs/cover_letters/` for new opportunities
4. **Customize Letters**: While auto-generated, always review and personalize before sending
5. **Track Applications**: Keep a separate spreadsheet of jobs applied to
6. **Monitor Logs**: Check `logs/job_search.log` for any errors

## 🚧 Limitations

- **Web Scraping**: Some sites may block automated access (use respectfully)
- **Rate Limits**: OpenAI API has rate limits (sufficient for this use case)
- **Job Board Access**: LinkedIn/Indeed may require accounts or have restrictions
- **LLM Hallucinations**: Always verify job URLs and details before applying
- **Cover Letter Quality**: AI-generated, review and customize before sending

## 🔮 Future Enhancements

Potential improvements (not yet implemented):

- [ ] Email integration to automatically send applications
- [ ] LinkedIn API integration for better job discovery
- [ ] Database storage instead of CSV
- [ ] Web dashboard for monitoring
- [ ] Multi-language support
- [ ] Resume tailoring for each job
- [ ] Interview preparation suggestions
- [ ] Salary negotiation insights
- [ ] Application status tracking
- [ ] Success metrics and analytics

## 🤝 Contributing

This is a learning project. Feel free to:
- Fork and modify for your needs
- Add new features
- Improve prompts and scoring logic
- Share your experiences

## 📄 License

This project is for educational and personal use. Please respect:
- OpenAI's terms of service
- Website terms of service when scraping
- Privacy laws regarding personal data

## 🙏 Acknowledgments

- **CrewAI**: Multi-agent orchestration framework
- **OpenAI**: GPT-4o-mini language model
- **Playwright**: Web scraping and automation
- **UV**: Fast Python package manager

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review CrewAI documentation: https://docs.crewai.com
3. Check OpenAI API docs: https://platform.openai.com/docs

---

**⚠️ Disclaimer**: This tool is for personal job search automation. Always review generated content before sending. Use web scraping responsibly and respect websites' terms of service. The quality of results depends on the quality of your CV and the specificity of your conditions.

**🎯 Goal**: Help you find relevant jobs and save time on repetitive tasks, allowing you to focus on customizing applications and preparing for interviews!

---

Made with 🤖 AI and ❤️ for job seekers
