#Longest Word in a Sentence

#sentence = input("Enter a sentence: ")
#words = sentence.split()

#longest_word = ""
#for word in words:
#    if len(word) > len(longest_word):
#        longest_word = word

#print("Longest word in the sentence:", longest_word)

#Logical

sentence = input("Enter a sentence: ")

char =""
longest_word = ""

for i in range(len(sentence)):
    if sentence[i]!=" ":
        char+=sentence[i]

    else:
        if len(char) > len(longest_word):
            longest_word = char
        char = ""

if len(char) > len(longest_word):
    longest_word = char

print("Longest word in the sentence:", longest_word)