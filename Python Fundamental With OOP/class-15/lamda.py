
# lamda fuction - How does it work in python
def sum(a,b):
    sum = a + b
    return sum
x = 50
y = 20
result = sum(x,y)
print(result)

print("---------------------")
# using lambda  (lambda arguments: expression)
add = lambda a , b : a + b
result = add(70, 30)
print(result)


square = lambda num : num*num
print(square(5))

# Check even or odd
check_even = lambda num: "even" if num % 2 ==0 else "odd"

print(check_even(10))
print(check_even(7))