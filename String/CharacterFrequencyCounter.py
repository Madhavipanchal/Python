#CharacterFrequencyCounter.py

word = input("Enter a word: ")
result=""

for char in word:

   if char not in result:
      result += char + "=" + str(word.count(char)) + "\n"
   

print(result)