"""Unit tests for URL tracker tool."""

from tools.url_tracker import URLTrackerTool


def test_add_url():
    """Test adding a URL to tracker."""
    tracker = URLTrackerTool()
    result = tracker._run(action="add", url="https://example.com/job1")
    print("Test 1: Adding a URL")
    print(result)
    assert "added" in result.lower() or "success" in result.lower()


def test_check_existing_url():
    """Test checking if URL exists."""
    tracker = URLTrackerTool()
    
    # Add a URL first
    tracker._run(action="add", url="https://example.com/job1")
    
    # Then check if it exists
    print("\nTest 2: Checking if URL exists")
    result = tracker._run(action="check", url="https://example.com/job1")
    print(result)
    assert "exists" in result.lower() or "found" in result.lower()


def test_check_new_url():
    """Test checking a URL that hasn't been processed."""
    tracker = URLTrackerTool()
    print("\nTest 3: Checking a new URL")
    result = tracker._run(action="check", url="https://example.com/job2")
    print(result)
    assert result is not None


if __name__ == "__main__":
    test_add_url()
    test_check_existing_url()
    test_check_new_url()
