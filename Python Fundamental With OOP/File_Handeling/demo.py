import os

# f = open("demofile.txt")  open file default read mode a open hoi.
file = open("demofile.txt", "r") 
data = file.read()
print("Date of the file is: ",data)
file.close()

# If the file is located in a different location, you will have to specify the file path, like this:
# ific = open("C:\\Users\Admin\Desktop\IFIC_Bank_Report.txt","r")
# print(ific.read())

with open("demofile.txt") as f:
    print(f.read())
print()
print("---------------------------")

# Return the 5 first characters of the file:
f = open("demofile.txt", 'r')
print(f.read(10))
print()
print("---------------------------")

# Read one line of the file:
f = open("demofile.txt", 'r')
print(f.readline())
print()
print("---------------------------")

# By calling readline() two times, you can read the two first lines:
with open("demofile.txt") as f:
  print(f.readline())
  print(f.readline())
print()
print("---------------------------")

# By looping through the lines of the file, you can read the whole file, line by line:
with open("demofile.txt") as f:
   for x in f:
      print(x)
print()
print("---------------------------")

# Write to an Existing File
with open("demofile.txt","a") as f:
   f.write(" My name is Touhid Ur Rahman")
with open("demofile.txt") as f:
  print(f.read())
f.close()
print()
print("---------------------------")

with open("demofile.txt", "w") as f:
  f.write("Woops! I have deleted the content!")
#open and read the file after the overwriting:
with open("demofile.txt") as f:
  print(f.read())
print()
print("---------------------------")

# Create a New File
# f = open("mytxt.txt", "x")

# Delete a File
# To delete a file, you must import the OS module, and run its os.remove() function:

# os.remove("mytxt.txt")

# Check if file exists, then delete it:
if os.path.exists("mytxt.txt"):
  os.remove("mytxt.txt")
else:
  print("The file does not exist")

