from functions.get_file_content import get_file_content

# 1. Test lorem.txt (Truncation)
lorem = get_file_content("calculator", "lorem.txt")
print(f"Lorem length: {len(lorem)}")
if "[...File \"lorem.txt\" truncated" in lorem:
    print("Truncation message found.")

# 2. Test main.py (This contains 'def main():')
print(get_file_content("calculator", "main.py"))

# 3. Test pkg/calculator.py (This contains 'def _apply_operator(self, operators, values)')
print(get_file_content("calculator", "pkg/calculator.py"))

# 4. Test Error: Outside directory
print(get_file_content("calculator", "/bin/cat"))

# 5. Test Error: File not found
print(get_file_content("calculator", "pkg/does_not_exist.py"))