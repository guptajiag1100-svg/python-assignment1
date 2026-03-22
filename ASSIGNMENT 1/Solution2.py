"""
Write a Python program that:
1.  Takes a user's first name and last name as input.
2.  Concatenates the first name and last name into a full name.
3.  Prints a personalized greeting message using the full name.
"""
FirstName = input('Enter your first name:')
LastName = input('Enter your last name:')
fullName = FirstName + ' ' + LastName
print(fullName)

print("Hello,"+fullName+" "+"Welcome to Python learning program")
