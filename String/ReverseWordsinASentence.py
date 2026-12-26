#ReverseWordsinASentence.py

# default methods
#sentence = input("Enter a sentence: ")
#words = sentence.split()
#reversed_words = words[::-1]
#reversed_sentence = " ".join(reversed_words)
#print(reversed_sentence)

#By logical
sentence = input("Enter a sentence: ")

char =""
result=""

for i in range(len(sentence)-1, -1, -1):
    if sentence[i] != " ":
        char = sentence[i] + char

    else:
        print(char)
        char = ""

result += char + " "

print(result)