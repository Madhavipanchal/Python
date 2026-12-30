#FibonacciSeries.py

#The Fibonacci Series is a sequence of numbers where each new number is the sum of the previous two numbers.
# Add the last two numbers to get the next number.

num = int(input("Enter the number of terms in the Fibonacci series: "))

a, b = 0, 1

while a <= num:  # this will print till the equal & less than n
    print(a, end=" ")
    c = a + b
    a = b
    b = c

# print nums as n given in the input

num = int(input("Enter the number of terms in the Fibonacci series: "))
a,b = 0, 1

for i in range(num): # will print numbers equal to the num given.
    print(a, end=" ")
    c = a + b
    a = b
    b = c

