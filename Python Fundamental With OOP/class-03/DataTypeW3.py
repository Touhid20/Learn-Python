# Getting the Data Type
x = 5
print(type(x))

# Setting the Data Type
x = "Hello World"
print(type(x))

x = 20.5
#display x:
print(x)
# display data type of x:
print(type(x))

x = 1j
#display x:
print(x)
# display data type of x:
print(type(x))

x = ["apple", "banana", "cherry"]
#display 2nd value of x:
print(x[1])
# display data type of x:
print(type(x))

print("tuple variable")
x = ("apple", "banana", "cherry")
#display 2nd value of x:
print(x)
# display data type of x:
print(type(x))

""" The main difference is:
- List: Mutable (you can change, add or remove elements).
- Tuple: Immutable (you cannot change, add or remove elements after creation). """

employee = ["rahin","karim","almin"]
employee.append("sakib")
print(employee)
employee[2] = "alamin"
print(employee)
employee.remove("karim")
print(employee)

x = range(6)

#display x:
print(x)

#convert to list to display the content of x:
print(list(x))

x = {"name" : "John", "age" : 36}

#display x:
print(x)

#display the data type of x:
print(type(x)) 

x = {"apple", "banana", "cherry"}

#display x:
print(x)

#display the data type of x:
print(type(x)) 

x = frozenset({"apple", "banana", "cherry"})

#display x:
print(x)

#display the data type of x:
print(type(x)) 

x = True

#display x:
print(x)

#display the data type of x:
print(type(x)) 

x = b"Hello"

#display x:
print(x)

#display the data type of x:
print(type(x)) 

x = bytearray(5)

#display x:
print(x)

#display the data type of x:
print(type(x)) 

x = memoryview(bytes(5))

#display x:
print(x)

#display the data type of x:
print(type(x)) 

x = None

#display x:
print(x)

#display the data type of x:
print(type(x)) 

# Setting the Specific Data Type
# If you want to specify the data type, you can use the following constructor functions:
print("specific data type")
x = str("Hello World")
print(type(x))

x = int(20)

#display x:
print(x)

#display the data type of x:
print(type(x))

x = float(20.5)
print(type(x))

x = complex(5j)
print(type(x))

x = list(("banana", "mango","cherry"))
print(x)
print(type(x))

x = tuple(("apple", "banana","cherry"))
print(x)
print(type(x))

x = range(3, 10)
#display x:
print(x)
print(type(x))
#convert to list to display the content of x:
x = (list(x))
print(x)
print(type(x))

x = dict(name="John", age=36)
#display x:
print(x)
#display the data type of x:
print(type(x)) 

x = set(("apple", "banana","cherry"))
print(x)
print(type(x)) 

x = frozenset(("apple", "banana", "cherry"))
#display x:
print(x)
#display the data type of x:
print(type(x)) 

x = bool(5)
#display x:
print(x)
#display the data type of x:
print(type(x)) 

x = bytes(5)
#display x:
print(x)
#display the data type of x:
print(type(x)) 

x = memoryview(bytes(5))
#display x:
print(x)
#display the data type of x:
print(type(x)) 


