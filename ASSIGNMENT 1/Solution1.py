"""
Write a Python program that does the following:
1.  Takes two numbers as input from the user.
2.  Performs the basic mathematical operations on these two numbers:
o	Addition
o	Subtraction
o	Multiplication
o	Division
3.  Displays the results of each operation on the screen. 
"""

num1 = int(input('Enter your frist number:'))

num2 = int(input('Enter your second number:'))



#Additon
Addition_solution = num1 + num2

#Subtraction
Subtraction_solution = num1  - num2

#Multiplication
Multiplication_solution = num1 * num2

#Division
Division_solution = num1 / num2

#Display the result
Result = (Addition_solution, Subtraction_solution, Multiplication_solution, Division_solution)
print(Result)