# The try block lets you test a block of code for errors.
try:
    number = 10 /0
    print(number)
except:                       #The except block lets you handle the error.
    print("10 can't be divided by zero.")

print()
print("--------------------------")

try:
    number = 10 / 2
    print("Division successful")

except ZeroDivisionError:
    print("Cannot divide by zero")

else:                                # The else block lets you execute code when there is no error.
    print("No error occurred!")

print()
print("--------------------------")

try:
    number = 10 / 0
    print(number)

except ZeroDivisionError:
    print("Cannot divide by zero!")

finally:         # The finally block lets you execute code, regardless of the result of the try- and except blocks.
    print("Program execution completed!")


