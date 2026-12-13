# dictionary

# Key - index name

car = {"brand": "toyota", "color": "red", "price": 5000000}
print(car)

# acccess to dictionary value using key 
print(car["brand"])
# display key name 
print(car.keys())
# display only values
print(car.values())

# iterate dictioonary
for i in car:
    print(i)
print("-----------------------")
# display valuees only
for i in car.values():
    print(i)
print("-----------------------")
# display key and values
for i,j in car.items():
    print(i,j)