# Function

# built-in function
# user-define function

# def sum(x,y):
#     sum = x + y
#     # print(sum)
#     return sum

# result = sum(10,50)
# print(result)

# How to declare global variable inside function.
# lamda fuction - How does it work in python
# string methods

def sum(x:int, y: int) -> int:
    sum = x + y
    return sum
a = 30
b = 20
result = sum(a,b)
print(result)

# How to declare global variable inside function.

counter = 10
def update_counter():
    global counter
    counter = 20
update_counter()
print("Counter:",counter)

# lamda fuction - How does it work in python

