#ValidEmailRegex.py

import re


email = input("Enter your email address: ")

pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

if re.match(pattern, email):
    print("Valid email address.")
else:
    print("Invalid email address.")

#   r                   Raw string.
#   ^	                Start of string
#   [a-zA-Z0-9._%+-]+	Username characters
#   @	                Mandatory @ symbol
#   [a-zA-Z0-9.-]+	    Domain name
#   \.	                Mandatory dot
#   [a-zA-Z]{2,}	    Extension with at least 2 letters
#   $	                End of string