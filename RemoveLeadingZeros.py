#RemoveLeadingZeros.py
#in: 00100
# op: 100

number = input("Enter a number with leading zeros: ")
output = ''
first_Non_zero_found = False
for i in number:

    
    if i != '0':
        first_Non_zero_found = True
        
    if first_Non_zero_found:
        output += i
print("Number without leading zeros:", output)