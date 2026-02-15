"""Unit tests for web search tools."""

from tools.web_search import WebSearchTool, JobScraperTool


def test_job_scraper():
    """Test job scraper tool with Playwright."""
    print("=" * 60)
    print("TEST: Job Scraper Tool with Playwright")
    print("=" * 60)

    scraper_tool = JobScraperTool()

    # Test with real job URLs (try a few different sites)
    test_urls = [
        "https://www.python.org/jobs/",
        # Add more URLs here to test
    ]

    for url in test_urls:
        print(f"\nScraping: {url}")
        result = scraper_tool._run(url)
        print(result[:800])  # Print first 800 characters
        print("\n" + "-" * 60)
        assert result is not None, f"Scraper should return content for {url}"


if __name__ == "__main__":
    test_job_scraper()
