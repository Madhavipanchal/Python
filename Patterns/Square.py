# Draw Square Pattern till the given number of rows
n=int(input("Enter the number of rows: "))
for i in range(1,n+1):
    print('* '*n) # *'' used to print the stars in the same line


# Draw Square Pattern using the given number
d=int(input("Enter the number of rows: "))
for i in range(1,d+1):
    print((str(d)+' ')*d) 
# converted num to str, else we will get 
# TypeError: unsupported operand type(s) for +: 'int' and 'str'


# Draw Square Pattern using the given number starting from 1 till the given number
#in =   3
# op = 111
#      222
#      333

k=int(input("Enter the number of rows: "))
for i in range(1,k+1):
    print((str(i)+' ')*k)

#Print square pattern using with fixed alphabet symbol
a=int(input("Enter the number of rows: "))
for i in range(1,a+1):
    print((str('A')+' ')*a)
