#ArmstrongNumberChecker.py

'''An Armstrong number is a number where:

The sum of each digit raised to the power of the total number of digits is equal to the original number.

Example 1: 153
153 has 3 digits.

So, we take each digit and raise it to the power of 3.
\[153 = 1^3 + 5^3 + 3^3\]'''

num = input("Enter Value : ")
n = int(num)
original = n
l = len(str(num))
res = 0


while n > 0:
    digit = n % 10 #reminder # comes first else it will update the value of below n
    n = n // 10  # new num 
    res += digit ** l #stores the power of digit and add to res

if (res == original):
    print("Armstrong")

else:
    print("Not armstrong")

