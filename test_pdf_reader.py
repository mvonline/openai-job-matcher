from tools.pdf_reader import PDFReaderTool

# Create tool instance
pdf_tool = PDFReaderTool()

# Test it (make sure you have a CV.pdf in data/ folder)
result = pdf_tool._run("data/CV.pdf")

print("=" * 50)
print("PDF Content:")
print("=" * 50)
print(result)