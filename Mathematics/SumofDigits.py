#SumofDigits.py
n = int(input("Enter number: "))
l = len(str(n))
sum = 0

while n > 0:
    digit = n % 10
    n = n //10
    sum = sum + digit

print(sum)
