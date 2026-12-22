n=int(input("Enter the number of rows: "))

for i in range(1,n+1):

    # Print spaces
    for j in range(n-i): #Spaces = n - i
      print((' '),end='') #Prints space without a new line

    # Print stars
    for k in range(2*i-1): #Stars = 2 * i - 1
        print('*', end='') #Prints * without a new line

    print()