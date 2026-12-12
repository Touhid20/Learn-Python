number = int(input("Enter Number: "))
# calculate sum for even number first
even_sum = 0
for  i  in range(2,number, 2):
    even_sum +=i
print("Even Sum : ",even_sum)

# calculate Odd sum
odd_sum = 0
i = 1
while i <= number:
    odd_sum +=i
    i +=2 
print("sum of Odd numbers: ",odd_sum)