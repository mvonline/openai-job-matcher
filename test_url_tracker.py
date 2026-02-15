from tools.url_tracker import URLTrackerTool

# Create tool instance
tracker = URLTrackerTool()

# Test adding a URL
print("Test 1: Adding a URL")
result1 = tracker._run(action="add", url="https://example.com/job1")
print(result1)

# Test checking if URL exists
print("\nTest 2: Checking if URL exists")
result2 = tracker._run(action="check", url="https://example.com/job1")
print(result2)

# Test checking a new URL
print("\nTest 3: Checking a new URL")
result3 = tracker._run(action="check", url="https://example.com/job2")
print(result3)