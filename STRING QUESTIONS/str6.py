#Write a Python program to insert space before every capital letter appears in a given word.
string = "PythonProgramming"
result = ""
for char in string:
    if char.isupper() and result:
        result += " "  # Add space before capital letter, but not at the start
    result += char
print(result)