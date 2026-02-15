"""Unit tests for text reader tool."""

from tools.text_reader import TextReaderTool


def test_text_reader():
    """Test text file reading functionality."""
    # Create tool instance
    text_tool = TextReaderTool()

    # Test it
    result = text_tool._run("data/conditions.txt")

    print("=" * 50)
    print("Conditions Content:")
    print("=" * 50)
    print(result)

    assert result is not None, "Text content should not be None"


if __name__ == "__main__":
    test_text_reader()
