#in=4       #i=4, i=0,1,2,3
#op =  A   # ASCI no of A = 65
#      B B
#      C C C
#      D D D D

n=int(input("Enter the number of rows: "))
for i in range(1,n+1):
    print((str(chr(64+i))+' ')*(i)) # chr() used to convert the ASCII value to character

# print triangle
#in=4
#op=  A A A A
#     B B B
#     C C
#   D

n=int(input("Enter the number of rows: "))
for i in range(1,n+1):
    print((str(chr(64+i))+' ')*(n-i+1)) # chr() used to convert the ASCII value to character

# Left triangle star pattern
import sys
n = int(sys.stdin.readline())
for i in range(n):
    print(('*')*(n-i))