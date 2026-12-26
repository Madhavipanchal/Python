#FirstLetterofEachWord.py

sentance = input("Enter a sentence: ")
output=""

for i in range(len(sentance)):
    if i==0:
        output += sentance[i]

    if sentance[i] == " " and i+1 < len(sentance):
        output += sentance[i+1]
        

print("First letters of each word:", output)

# Approach 2
sentence = input("Enter a sentence: ")
firstletter=""

for i in range(len(sentence)):
    if i == 0 or sentence[i-1] == " ":
        firstletter+= sentence[i]
print(firstletter)