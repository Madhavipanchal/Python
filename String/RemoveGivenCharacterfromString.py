#RemoveGivenCharacterfromString.py

string = input("Enter a string: ")
ch = input("Enter a character to remove: ")

output = ""

for i in range(len(string)):
    if string[i] != ch:
        output += string[i]

print("String after removing character:", output)























