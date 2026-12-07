from functions.get_file_content import get_file_content


result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")

file="main.py"
print(get_file_content("calculator", file))

file="pkg/calculator.py"
print(get_file_content("calculator", file))

file="/bin/cat"
print(get_file_content("calculator", file))

file="pkg/does_not_exist.py"
print(get_file_content("calculator", file))
