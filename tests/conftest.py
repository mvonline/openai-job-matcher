"""Pytest configuration and fixtures."""

import pytest
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
import sys
sys.path.insert(0, str(project_root))


@pytest.fixture
def project_root_path():
    """Provide project root path."""
    return project_root


@pytest.fixture
def test_data_dir():
    """Provide path to test data directory."""
    return project_root / "data"


@pytest.fixture(autouse=True)
def load_env():
    """Load environment variables for tests."""
    from dotenv import load_dotenv
    load_dotenv()
    yield
