#RemoveAllWhiteSpaces.py
name = input("Enter your name: ")

for char in name:
    if char != " ":
        print(char, end="")
        
