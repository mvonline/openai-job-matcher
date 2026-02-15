from tools.text_reader import TextReaderTool

# Create tool instance
text_tool = TextReaderTool()

# Test it
result = text_tool._run("data/conditions.txt")

print("=" * 50)
print("Conditions Content:")
print("=" * 50)
print(result)