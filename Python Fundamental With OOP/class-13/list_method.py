
# append()	Adds an element at the end of the list
fruits = ["apple", "banana", "cherry"]
fruits.append("orange")
print(fruits)
print("-----------------------------")

# clear()	Removes all the elements from the list
fruits = ["apple", "banana", "cherry"]
fruits.clear()
print(fruits)
print("-----------------------------")

# copy()	Returns a copy of the list
fruits = ['apple', 'banana', 'cherry', 'orange']
x = fruits.copy()
print(x)
print("-----------------------------")

# count()	Returns the number of elements with the specified value
fruits = ['apple', 'banana', 'cherry', 'orange',"cherry"]
print(fruits.count("cherry"))
print("-----------------------------")

# extend()	Add the elements of a list (or any iterable), to the end of the current list
fruits = ['apple', 'banana', 'cherry']
cars = ['Ford', 'BMW', 'Volvo']
fruits.extend(cars)
print(fruits)
print("-----------------------------")

# index()	Returns the index of the first element with the specified value
fruits = ['apple', 'banana', 'cherry']
x = fruits.index("banana")
print(x)
print("-----------------------------")

# insert()	Adds an element at the specified position
fruits = ['apple', 'banana', 'cherry']
fruits.insert(1, "orange")
fruits.insert(4, "mango")
print(fruits)
print("-----------------------------")

# pop()	Removes the element at the specified position
fruits = ['apple', 'banana', 'cherry', 'Ford', 'BMW', 'Volvo']
fruits.pop(4)
print(fruits)
print("-----------------------------")

# remove()	Removes the item with the specified value
fruits = ['apple', 'banana', 'cherry', 'Ford']
fruits.remove("Ford")
print(fruits)
print("-----------------------------")

# reverse()	Reverses the order of the list
fruits = ['apple','cherry','banana']
fruits.reverse()
print(fruits)
print("-----------------------------")

# sort()	Sorts the list
""" 
sort() method default order is Ascending Order.
 """
numbers = [5, 2, 8, 1, 9, 3]
numbers.sort()
print(numbers)
# print reverse(or decending order)
print("---------------------------")
numbers.sort(reverse=True)
print(numbers)