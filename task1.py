# Task 1: Perform Basic Mathematical Operations
# Problem Statement:
#  Write a Python program that does the following:
# 1.  Takes two numbers as input from the user.
# 2.  Performs the basic mathematical operations on these two numbers:
# o	Addition
# o	Subtraction
# o	Multiplication
# o	Division
# 3.  Displays the results of each operation on the screen.






a=int(input("Enter the first number : "))
b=int(input("Enter the second number : "))

sum=a+b
Subtraction=a-b
Multiplication=a*b
Division=a/b

print("Addition : ",sum)
print("Subtraction : ",Subtraction)
print("Multiplication : ",Multiplication)
print("Division : ",Division)

# @HYDRA05 ➜ /workspaces/python-task-module2 (main) $ python3 task1.py
# Enter the first number : 5
# Enter the second number : 10
# Addition :  15
# Subtraction :  -5
# Multiplication :  50
# Division :  0.5