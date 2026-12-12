# Logical or operator
name = "Touhid"
phone = "01777577533"

size_name = len(name)
size_phone = len(phone)



if(name == "" or phone == ""):
    print("Name can not  be null or empty")
else:
    if(size_name < 3):
        print("The name length must be minimum 3")
    elif(size_phone != 11):
        print("The Phone number length must be equal to 11")
    else:
        print("Success.")
        

print()
print("-----------------------")
print()

# logical and operator
# ------------------------
# Truth table for and operator
# -> 0 and 0 = 0 → Both inputs are FALSE.
# -> 0 and 1 = 0 → One input is FALSE.
# -> 1 and 0 = 0 → One input is FALSE.
# -> 1 and 1 = 1 → Both inputs are TRUE.

user_name = "touhid"
user_password = "12345"

if user_name == "touhid" and user_password == "12345":
    print("Login Successful!")
else:
    print("Invalid Username or Password!")