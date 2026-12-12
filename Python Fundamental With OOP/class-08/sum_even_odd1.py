number = int(input("Enter Number: "))
# calculate sum for even number first
even_sum = 0
odd_sum = 0

for i in range (1,number):
    if(i % 2 == 1):
        odd_sum +=i
    else:
        even_sum +=i

print("The sum of all odd numbers: ",odd_sum)

print("The sum of all even numbers: ",even_sum)