"""Unit tests for PDF reader tool."""

from tools.pdf_reader import PDFReaderTool


def test_pdf_reader():
    """Test PDF reading functionality."""
    # Create tool instance
    pdf_tool = PDFReaderTool()

    # Test it (make sure you have a CV.pdf in data/ folder)
    result = pdf_tool._run("data/CV.pdf")

    print("=" * 50)
    print("PDF Content:")
    print("=" * 50)
    print(result)

    assert result is not None, "PDF content should not be None"


if __name__ == "__main__":
    test_pdf_reader()
