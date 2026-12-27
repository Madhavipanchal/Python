#CheckifTwoStringsAreRotations.py
#s1= abcd
#s2= cdab

s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if len(s1) == len(s2):
    if s2 in s1+s1:
        print("Yes, the strings are rotations of each other.")

    else:
        print("No, the strings are not rotations of each other.")