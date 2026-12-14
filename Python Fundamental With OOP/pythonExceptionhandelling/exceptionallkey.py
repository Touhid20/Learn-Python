try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

except ValueError:
    print("Error: Please enter a valid number!")

else:
    print("Result:", result)
    print("Calculation successful!")

finally:
    print("Thank you for using our program!")