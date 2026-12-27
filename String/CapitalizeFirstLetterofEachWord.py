#CapitalizeFirstLetterofEachWord.py

input_string = input("Enter a string: ")
words = input_string.split()
for i in words:
    print(i.capitalize(), end=" ")

#logical

sentence = input("Enter a sentence: ")
sentence1 = ""

for i in range(len(sentence)):
    if i==0 or sentence[i-1]==" ":
        sentence1 += sentence[i].upper()

    else:
         sentence1 += sentence[i].lower()

print(sentence1)