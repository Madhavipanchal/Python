#RemoveDuplicateCharacters.py
name = input("Enter your name: ")
result = ""

for char in name:
    if char not in result:
        result += char
    else:
        continue
print("String after removing duplicate characters:", result)