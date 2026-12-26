#FirstNonRepeatedCharacter.py

string = input("Enter a string: ")  
for char in string:
    if string.count(char) == 1:
        print("First non-repeated character:", char)
        break
else:
    print("No non-repeated character found.")


s = input().strip()

# Print the first non-repeated character in s, or 'None'
for i in range(len(s)):
    found = False

    for j in range(len(s)):
        if i != j and s[i] == s[j]:
            found = True
            break

    if not found:
        print(s[i])
        break
else:
    print("None")