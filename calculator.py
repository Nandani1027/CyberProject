print("Simple Calculator")

while True:

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))


print("Choose operation:")
print("+ Addition")
print("- Subtraction")
print("* Multiplication")
print("/ Division")


choice =input("Enter your choice: ")

if choice == "+":
    print("Result:", num1 + num2)
elif choice == "-":
    print("Result:", num1 - num2)
elif choice == "*":
    print("Result:", num1 * num2)
elif choice == "/":
    if num2 == 0:
        print("Error:Cannot divide by zero")
    else:
        print("Result:", num1 / num2)
        
else:
    print("wrong choice")
repeat = input("Do you want to calculate again? (y/n): ")

    if repeat.lower() != "y":
        print("Calculator closed")
        break
    
