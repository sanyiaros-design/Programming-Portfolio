operator = input("Enter an operator (+, -, *, /): ")

try:
    first_number = float(input("Enter the first number: "))
except:
    print("Please enter a valid number!")

try:
    second_number = float(input("Enter the second number: "))
except:
    print("Please enter a valid number!")

if operator == "+":
    result = first_number + second_number
elif operator == "-":
    result = first_number - second_number
elif operator == "/":
    result = first_number / second_number
elif operator == "*":
    result = first_number * second_number
else:
    print("Please enter a valid operator!")

if result == int(result):
    result = int(result)

print(f"The result is {result}")