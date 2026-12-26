#in 5 5 5
#out Equilateral

#in 5 5 3
#out Isosceles

#Input 10 10 15
#Output Isosceles

a, b, c = map(int, input().split())
if( a==b and  b==c and c==a):
    print("Equilateral")
elif( a==b or b==c or c==a):
    print("Isosceles")
else:
    print("Scalene")