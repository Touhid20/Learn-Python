# 01 / PRACTICE
print("Qa: 04")


print("Name: Thouhid Ur Rahman")
print("Class: 12")
print("Roll: 10")
print("----------------------")


print("Qa: 05")

print('Tea','Puri')
print('Tea', end=' ')
print('Puri')
print("----------------------")
print("Qa: 06")
price = 10 
print(price)
print('price')
print("----------------------")

print("Qa: 07")
# total_bill(Right)
# 2student(Wrong variable name can not start with numbers)
# my name (Wrong space not allow)
# _count = (Right)
# if (Wrong Keyword not allow)
# roll2(Right)
print("----------------------")

print("Qa: 08")
x = 12
x = x + 3
x = x - 2
print(x)
print("----------------------")

print("Qa: 09")
# 25, 25.0, "25", True, False
print(type(25))
print(type(25.0))
print(type("25"))
print(type(True))
print(type(False))
print("----------------------")

print("Qa: 11")
int('40')
int('4.5') #(Value Error)
float('4.5') 
int(4.5)
float('abc') #(Value Error)
print("----------------------")

print("Qa: 11")
int('40')
int('4.5') #(Value Error)
float('4.5') 
int(4.5)
float('abc') #(Value Error)
print("----------------------")

print("Qa: 12")
user_name = input("Enter User Name: ")
print("Wellcome ",user_name)
print("----------------------")

print("Qa: 13")
num1 = input("Enter first number: ")
num2 = input("Enter second number: ")
result_sum = num1 + num2
print("Sum of Two number is :",result_sum)
print("----------------------")

print("Qa: 14")
sugar_weight = float(input("Enter sugar weigt: "))
result = sugar_weight * 2
print("The result is :",result_sum)
print("----------------------")

print("Qa: 15")
a = input('First: ')
b = input('Second: ')
print(a + b) #Output wull be 52 because python always input string
print("----------------------")

print("Qa: 17")
length = 17
width = 17
area = length * width
perimeter = 2 * (length + width)
print("Area of Rectangel is: "+ area)
print("Perimeter of Rectangel is: "+ perimeter)
print("----------------------")

print("Qa: 18")
Puri = 29
remainder = 29 % 6
print("Remainder: "+ remainder)
print("----------------------")

print("Qa: 19")
number = 438
last_digit = number % 10
print("Last Digit: "+ last_digit)
print("----------------------")

print("Qa: 20")
shingara = 10
puri = 5
Cha = 15
quan_s = int(input("Enter quantity of shingra: "))
quan_p = int(input("Enter quantity of pori: "))
quan_c = int(input("Enter quantity of Cha: "))
result = (shingara * quan_s) + (puri * quan_p) + (Cha * quan_c)
print("Total bill is: ", result)
print("----------------------")

print("Qa: 21")
bill = 50
print(bill == 50, bill != 50)
print(bill > 50, bill < 50)
print(bill >= 50, bill <= 50)
print("----------------------")

print("Qa: 22")
product_price = float(input("Enter product price: "))
given_money = float(input("Enter your giving price: "))
return_money = given_money - product_price
print("Return price is: ",return_money)
print("----------------------")

print("Qa: 23")
number = int(input("Enter a number : "))
if(number % 2 == 0):
    print("Even")
else:
    print("Odd")
print("----------------------")

print("Qa: 24")
result = int(input("Enter your result: "))

if(result >= 33):
    print("Pass")
else:
    print("Fail")
print("----------------------")

print("Qa: 25")
number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number: "))
if(number1 > number2):
    print("Eldest number is: ",number1)
else:
    print("Eldest number is: ",number2)
# another way
result = number1 if number1 > number2 else number2
print("----------------------")


print("Qa: 26")
bill_amout = int(input("Enter first number: "))
if(bill_amout > 50):
    print("Final bill with 5 taka discount : ",(bill_amout -5) )
else:
    print("Bill amount: ",bill_amout)
print("----------------------")

print("Qa: 27")
shop_stock = int(input("Enter first number: "))
userdemand = int(input("Enter first number: "))
if(shop_stock > userdemand):
    print("Available")
else:
    print("Stock not enough")
print("----------------------")




print("Qa: 28")
bill = 50
if bill > 50:
     print('Discount')
else:
     print('No discount')
print('Thank you')

print("----------------------")


print("Qa: 29")
canteen_bill = int(input("Canteen Bill amount: "))
recieve_money = int(input("Recieve Money from user: "))
if(recieve_money >= canteen_bill):
    if(recieve_money > canteen_bill):
          print("Return money is: ",(recieve_money - canteen_bill))
    else:
        print("Thank you")
else:
    print("There is no enough meoney to pay")
print("----------------------")

print("Qa: 30")
shingara = 10
puri = 5
Cha = 15
quan_s = int(input("Enter quantity of shingra: "))
quan_p = int(input("Enter quantity of pori: "))
quan_c = int(input("Enter quantity of Cha: "))


total_bill = (shingara * quan_s) + (puri * quan_p) + (Cha * quan_c)
if(total_bill > 50):
    print("Get discoun 5 taka, your bill: ",(total_bill-5))
else:
    print("Your bill: ",total_bill)
print("----------------------")

