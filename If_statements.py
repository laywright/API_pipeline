""" 
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operand = input("Enter operand (+, -, *, /): ")
if operand == "+":
    print("The sum is:", num1 + num2)
elif operand == "-":
    print("The difference is:", num1 - num2)
elif operand == "*":
    print("The product is:", num1 * num2)
elif operand == "/":
    print("The quotient is:", num1 / num2)
else:
    print("Invalid operand")

int (input("Enter your age : "))
if age < 13:
    print("You are a child.") 
elif 13 <= age < 20:
    print("You are a teenager.")
elif 20 <= age < 65:
    print("You are an adult.")
else:
    print("You are a senior citizen.") #
"""
"""
user_input = float(input("Enter a number: "))
if user_input == 0:
    print("The number is zero.")
elif user_input > 0:
    print("The number is positive.")
else:
    print("The number is negative.") 
"""     

user_input = input("Enter a Grade ('A', 'B', 'C', 'D', 'F'): ").upper()
if user_input == "A":
    print("Excellent!")
elif user_input == "B":
    print("Well done!")
elif user_input == "C":
    print("Good.") 
elif user_input == "D":
    print("You passed.")
elif user_input == "F":
    print("Better try again.")
else:
    print("Invalid grade entered.")                      