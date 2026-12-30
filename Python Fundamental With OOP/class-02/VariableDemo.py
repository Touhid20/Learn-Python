x= 5
x= 'Touhid'

print(x)
# print(y)

# Casting
x = str(3)    # x will be '3'
y = int(3)    # y will be 3
z = float(3)  # z will be 3.0
print(x) 
print(y) 
print(z) 

#  Get the type
x  = 5
y  = "Touhid"
print(type(x))
print(type(y))

# Single or Double Quotes
x = "John"
# is the same as
y = 'Touhid'
print(x)
print(y)

# Case-Sensitive
a = 4
A = "Sally"

print("Id:",a)
print("Name:"+ A)

# Assign multiple Variable
x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)

# One Value to Multiple Variables
x = y = z = "Orange"
print(x)
print(y)
print(z)

# Unpack a Collection
print("Unpack a Collectio")
fruits = ["apple", "banana", "chery"]
x, y, z = fruits
print(x)
print(y)
print(z)

# Output Variables
print("Output Variables")
print("--------------------")
x = "Python is awesome"
print(x)

# In the print() function, you output multiple variables, separated by a comma:
x = "Python"
y = "is"
z = "awesome"
print(x, y, z)

# You can also use the + operator to output multiple variables:
x = "Python "
y = "is "
z = "awesome2"
print(x + y + z)

# For numbers, the + character works as a mathematical operator:
x = 5
y = 10
print(x + y)
# In the print() function, when you try to combine a string and a number with the + operator, Python will give you an error:
x = 5
y = "John"
print(x, y)

# Python - Global Variables
print("-------------------")
x = "Awesome"
def my_func():
    print("python is", x)
my_func() 

print("-------------------")
x = "Awesome"
def my_func2():
    x = "fantastic"
    print("python is", x)
my_func2()

print("-------------------")
# The global Keyword
print("The global Keyword")
def my_func():
    global x 
    x = "fantastic"
my_func()
print("python is", x)

# Change global variable value inside the function using global keyword
global_var = "fantastic"
def my_func():
    global  global_var
    global_var = "Awesome"
my_func()
print("python is ", global_var)

print("-------------------")
print()

x = input("enter something: ")
print(type(x))
print(int(x))
