from functions.get_file_content import get_file_content
from config import MAX_CHARS

for file_path in ["main.py", "pkg/calculator.py", "/bin/cat", "pkg/does_not_exist.py"]:
    result = get_file_content("calculator", file_path)
    truncated = True if len(result) > MAX_CHARS else False
    print(result)   
