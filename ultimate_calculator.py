Python 3.13.9 (tags/v3.13.9:8183fa5, Oct 14 2025, 14:09:13) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
import math

history = []

def basic_operations():
    x = float(input("Enter first number: "))
    y = float(input("Enter second number: "))
    print("Choose operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exponentiation (x^y)")
    choice = input("Enter choice (1–5): ")

    result = None
    if choice == '1':
        result = x + y
    elif choice == '2':
        result = x - y
    elif choice == '3':
        result = x * y
    elif choice == '4':
        result = x / y if y != 0 else "Error: Cannot divide by zero"
    elif choice == '5':
        result = math.pow(x, y)
    else:
        print("Invalid choice")

    print("Result:", result)
    history.append(f"{x} op {y} = {result}")

def advanced_operations():
    print("Choose advanced operation:")
    print("6. Square Root")
    print("7. Cube Root")
    print("8. Logarithm (base 10)")
    print("9. Natural Logarithm (ln)")
    print("10. Sine")
    print("11. Cosine")
    print("12. Tangent")
    print("13. Factorial")
    print("14. Modulus (x % y)")
    choice = input("Enter choice (6–14): ")

    result = None
    if choice in ['6', '7', '8', '9', '13']:
        x = float(input("Enter number: "))
        if choice == '6':
            result = math.sqrt(x)
        elif choice == '7':
            result = x ** (1/3)
        elif choice == '8':
            result = math.log10(x)
        elif choice == '9':
            result = math.log(x)
        elif choice == '13':
            result = math.factorial(int(x))
    elif choice in ['10', '11', '12']:
        angle = float(input("Enter angle in degrees: "))
        radians = math.radians(angle)
        if choice == '10':
            result = math.sin(radians)
        elif choice == '11':
            result = math.cos(radians)
        elif choice == '12':
            result = math.tan(radians)
    elif choice == '14':
        x = float(input("Enter first number: "))
...         y = float(input("Enter second number: "))
...         result = x % y
...     else:
...         print("Invalid choice")
... 
...     print("Result:", result)
...     history.append(f"Advanced op result = {result}")
... 
... def view_history():
...     print("\n--- Calculation History ---")
...     if not history:
...         print("No calculations yet.")
...     else:
...         for entry in history:
...             print(entry)
... 
... def main():
...     while True:
...         print("\n--- Luke's Ultimate Calculator ---")
...         print("1. Basic Operations")
...         print("2. Advanced Operations")
...         print("3. View History")
...         print("4. Exit")
...         mode = input("Enter choice (1–4): ")
... 
...         if mode == '1':
...             basic_operations()
...         elif mode == '2':
...             advanced_operations()
...         elif mode == '3':
...             view_history()
...         elif mode == '4':
...             print("Goodbye!")
...             break
...         else:
...             print("Invalid choice")
... 
... main()
