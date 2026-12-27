#StringCompressionRunLength.py
#Input:aaabbcccc
#Output : a3b2c4
# There are three runs: aaa (a3), bb (b2), and cccc (c4), so the output is a3b2c4.

input = input("Enter a string: ")
result = ""
count =1
for i in range(len(input)-1):
    if input[i] == input[i+1]:
        count+=1
    else:
        result += input[i] + str(count)
        count=1

result += input[-1] + str(count)
print(result)



