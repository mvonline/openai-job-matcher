# Tests

This directory contains all tests for the CrewAI Job Application project.

## Structure

```
tests/
├── __init__.py
├── conftest.py              # Pytest configuration and fixtures
├── unit/                    # Unit tests for individual components
│   ├── __init__.py
│   ├── test_pdf_reader.py   # PDF reader tool tests
│   ├── test_text_reader.py  # Text reader tool tests
│   ├── test_url_tracker.py  # URL tracker tool tests
│   └── test_web_search.py   # Web search tool tests
└── integration/             # Integration tests for workflows
    ├── __init__.py
    ├── test_agent_data_extractor.py   # Data extraction workflow
    ├── test_agent_job_searcher.py     # Job search workflow
    └── test_full_workflow.py          # Complete extract → search → match workflow
```

## Running Tests

### Run all tests
```bash
pytest
```

### Run only unit tests
```bash
pytest tests/unit -m unit
```

### Run only integration tests
```bash
pytest tests/integration -m integration
```

### Run specific test file
```bash
pytest tests/unit/test_pdf_reader.py
```

### Run with verbose output
```bash
pytest -v
```

### Run tests that don't require API
```bash
pytest -m "not requires_api"
```

## Test Markers

- `unit` - Unit tests for individual components
- `integration` - Integration tests for multi-agent workflows
- `slow` - Tests that take longer to run
- `requires_api` - Tests that require API keys (OpenAI, etc.)

## Writing New Tests

1. Create a new test file: `test_<component>.py`
2. Use descriptive test function names: `test_<functionality>()`
3. Add docstrings explaining what is being tested
4. Use assertions to verify results
5. Use fixtures from `conftest.py` when needed

### Example Test

```python
def test_my_feature():
    """Test description of what is being tested."""
    # Arrange
    setup_data = ...
    
    # Act
    result = my_function(setup_data)
    
    # Assert
    assert result is not None
    assert result.status == "success"
```

## Prerequisites

- Environment variables configured in `.env`
- Required dependencies installed: `pip install -r requirements.txt`
- Optional: `pip install pytest` for running tests
