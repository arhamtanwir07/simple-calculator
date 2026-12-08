print("Welcome to Arham's Calculator <3")

num1 = float(input("Enter first number :"))
num2 = float(input("Enter second number :"))

print("Choose an operation : +, -, /, *, %, **, //")
operation = input("Enter Operation :")

if operation == "+":
    result = num1 + num2

elif operation == "-":
    result = num1 - num2

elif operation == "*":
    result = num1 * num2

elif operation == "/":
    if num2 == 0:
        result = "Error !"
    else:
        result = num1 / num2

elif operation == "%":
    if num2 == 0:
        result = "Error"
    else:
        result = num1 % num2

elif operation == "**":
    result = num1 ** num2

elif operation == "//":
    if num2 == 0:
        result = "Error"
    else:
        result = num1 // num2 

else:
    reult = "Invalid Operation !"


print("Result :", result )