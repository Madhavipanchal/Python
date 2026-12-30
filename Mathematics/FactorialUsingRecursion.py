#FactorialUsingRecursion.py

'''A recursive function is a function that calls itself again and again until a particular condition is satisfied.
# 5! = 5 × 4 × 3 × 2 × 1
#Instead of writing the complete multiplication, we can break it down:
# 5! = 5 × 4!
# 4! = 4 × 3!
# 3! = 3 × 2!
# 2! = 2 × 1!
# 1! = 1 '''

n = int(input("Enter a number to find its factorial: "))

def factorial(n):
    if n ==0 or n==1:
        return 1
    else:
        return n * factorial(n-1)

res = factorial(n)

print(res)

# Factorial with regular logic

n = int(input("Enter num for factorial: "))
res = 1

for i in range (n,1,-1):
    res = res*i

print(res)