name=input("Enter your name: ")

vowel=0
consonant=0

for char in name:
    if char in 'aeiouAEIOU':
        vowel+=1
    elif char.isalpha():
        consonant+=1

print("Number of vowels:", vowel)
print("Number of consonants:", consonant)