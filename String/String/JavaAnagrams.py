#JavaAnagrams.py
name1 = input("Enter the first string: ")
name2 = input("Enter the second string: ")

#with sorted function
if sorted(name1) == sorted(name2):
    print("The strings are anagrams.")
else:
    print("The strings are not anagrams.")


# with core   logic
if len(name1) != len(name2):
    print("The strings are not anagrams.")
else:
    for char in name1:
        if name1.count(char) != name2.count(char):
            print("The strings are not anagrams.")
            break
    else:
        print("The strings are anagrams.")