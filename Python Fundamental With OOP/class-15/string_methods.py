# capitalize()	Converts the first character to upper case
txt = "hello, and welcome to my world."
x = txt.capitalize()
print (x)
print()
print("--------------------------")

# casefold()	Converts string into lower case
txt = "Hello, And Welcome To My World!"
x = txt.casefold()
print(x)
print()
print("--------------------------")

# center()	Returns a centered string
txt = "banana"
# x = txt.center(20)
x = txt.center(40,"O")
print(x)
print()
print("--------------------------")

# count()	Returns the number of times a specified value occurs in a string
txt = "I love apples, apple are my favorite fruit"
x = txt.count("apple")
print(x)
print()
print("--------------------------")

# encode()	Returns an encoded version of the string
txt = "My name is Ståle"
x = txt.encode()
print(x)
print()
print("--------------------------")

# endswith()	Returns true if the string ends with the specified value
txt = "Hello, welcome to my world."
x = txt.endswith(".")
print(x)
print()
print("--------------------------")

# expandtabs()	Sets the tab size of the string
txt = "H\te\tl\tl\to"
x =  txt.expandtabs(2)
print(x)
print()
print("--------------------------")

# find()	Searches the string for a specified value and returns the position of where it was found
txt = "Hello, welcome to my world."
x = txt.find("welcome")
print(x)
print()
print("--------------------------")

# format()	Formats specified values in a string
txt = "For only {price:.2f} dollars!"
print(txt.format(price = 49))
print()
print("--------------------------")

# format_map()	Formats specified values in a string
# It works similarly to the format() method, but instead of passing dictionary values individually, you pass the entire dictionary.
# Syntax
# string.format_map(dictionary)
user = {
    "name": "Touhid",
    "age": 30,
    "profession": "Software Engineer"
}
message = "My name is {name}. I am {age} years old. I am a {profession}."
result = message.format_map(user)
print(result)
print()
print("--------------------------")


# index()	Searches the string for a specified value and returns the position of where it was found
txt = "Hello, welcome to my world."
x = txt.index("welcome")
print(x)
print()
print("--------------------------")


# isalnum()	Returns True if all characters in the string are alphanumeric
txt = "Company12"
x = txt.isalnum()
print(x)
print()
print("--------------------------")

# isalnum()	Returns True if all characters in the string are alphanumeric
txt = "CompanyX"
x = txt.isalpha()
print(x)
print()
print("--------------------------")

# isascii()	Returns True if all characters in the string are ascii characters
txt = "Company123"
x = txt.isascii()
print(x)
print()
print("--------------------------")

# isdecimal()	Returns True if all characters in the string are decimals
txt = "1234"
x = txt.isdecimal()
print(x)
print()
print("--------------------------")

# isdigit()	Returns True if all characters in the string are digits
txt = "50800"
x = txt.isdigit()
print(x)
print()
print("--------------------------")

# isidentifier()	Returns True if the string is an identifier 
#  check valid identifier.
txt = "demon"
x = txt.isidentifier()
print(x)
print()
print("--------------------------")

# islower()	Returns True if all characters in the string are lower case
txt = "hello world!"
x = txt.islower()
print(x)
print()
print("--------------------------")

# isnumeric()	Returns True if all characters in the string are numeric
txt = "565543"
x = txt.isnumeric()
print(x)
print()
print("--------------------------")

# isprintable()	Returns True if all characters in the string are printable
txt = "Hello! Are you #1?"
x = txt.isprintable()
print(x)

txt = "Hello!\nAre you #1?"
x = txt.isprintable()
print(x)
print()
print("--------------------------")

# isspace()	Returns True if all characters in the string are whitespaces
txt = "   "
x = txt.isspace()
print(x)

txt = " sdf  "
x = txt.isspace()
print(x)
print()
print("--------------------------")

# istitle()	Returns True if the string follows the rules of a title
txt = "Hello, And Welcome To My World!"
x = txt.istitle()
print(x)
print("--------------------------")
a = "HELLO, AND WELCOME TO MY WORLD"
b = "Hello"
c = "22 Names"
d = "This Is %'!?"

print(a.istitle())
print(b.istitle())
print(c.istitle())
print(d.istitle())
print()
print("--------------------------")

# isupper()	Returns True if all characters in the string are upper case
txt = "THIS IS NOW!"
x = txt.isupper()
print(x)
print()
print("--------------------------")


# join()	Joins the elements of an iterable to the end of the string
myTuple = ("John", "Peter", "Vicky")
x = "#".join(myTuple)
print(x)
print()
print("--------------------------")

# ljust()	Returns a left justified version of the string
txt = "banana"
x = txt.ljust(20)
print(x, "is my favorite fruit.")
print()
print("--------------------------")

# lower()	Converts a string into lower case
txt = "Hello my FRIENDS"
x = txt.lower()
print(x)
print()
print("--------------------------")

# lstrip()	Returns a left trim version of the string
txt = "     banana     "
x = txt.lstrip()
print("of all fruits", x, "is my favorite")
print()
print("--------------------------")

# maketrans()	Returns a translation table to be used in translations
txt = "Hello Sam!"
mytable = str.maketrans("S","P")
print(txt.translate(mytable))
print()
print("--------------------------")

# partition()	Returns a tuple where the string is parted into three parts
txt = "I could eat bananas all day"
x = txt.partition("bananas")
print(x)
print()
print("--------------------------")

# replace()	Returns a string where a specified value is replaced with a specified value
txt = "I like bananas"
x = txt.replace("bananas", "apples")
print(x)
print()
print("--------------------------")

# rfind()	Searches the string for a specified value and returns the last position of where it was found
txt = "Mi casa, su casa."
x = txt.rfind("casa")
print(x)
print()
print("--------------------------")

# rindex()	Searches the string for a specified value and returns the last position of where it was found
# note:The rindex() method raises an exception if the value is not found.
txt = "Mi casa, su casa."
x = txt.rindex("casa")
print(x)
print()
print("--------------------------")

# rjust()	Returns a right justified version of the string
txt = "banana"
x = txt.rjust(20)
print(x, "is my favorite fruit.")
print()
print("--------------------------")

# rpartition()	Returns a tuple where the string is parted into three parts
txt = "I could eat bananas all day, bananas are my favorite fruit"
x = txt.rpartition("bananas")
print(x)
print()
print("--------------------------")

# rsplit()	Splits the string at the specified separator, and returns a list
txt = "apple, banana, cherry"
x = txt.rsplit(", ")
print(x)
print()
print("--------------------------")

# rstrip()	Returns a right trim version of the string
txt = "     banana     "
x = txt.rstrip()
print("of all fruits", x, "is my favorite")
print()
print("--------------------------")

# split()	Splits the string at the specified separator, and returns a list
txt = "welcome to the jungle"
x = txt.split()   # You can specify the separator, default separator is any whitespace.
print(x)
print()
print("--------------------------")

# splitlines()	Splits the string at line breaks and returns a list
txt = "Thank you for the music\nWelcome to the jungle"
x = txt.splitlines()
print(x)
print()
print("--------------------------")

# startswith()	Returns true if the string starts with the specified value
txt = "Hello, welcome to my world."
x = txt.startswith("Hello")
print(x)
print()
print("--------------------------")

# strip()	Returns a trimmed version of the string
txt = "     banana     "
x = txt.strip()
print("of all fruits", x, "is my favorite")
print()
print("--------------------------")

# swapcase()	Swaps cases, lower case becomes upper case and vice versa
txt = "Hello My Name Is PETER"
x = txt.swapcase()
print(x)
print()
print("--------------------------")

# title()	Converts the first character of each word to upper case
txt = "Welcome to my world"
x = txt.title()
print(x)
print()
print("--------------------------")

# translate()	Returns a translated string
#use a dictionary with ascii codes to replace 83 (S) with 80 (P):
mydict = {83:  80}
txt = "Hello Sam!"
print(txt.translate(mydict))
print()
print("--------------------------")

# upper()	Converts a string into upper case
txt = "Hello my friends"
x = txt.upper()
print(x)
print()
print("--------------------------")

# zfill()	Fills the string with a specified number of 0 values at the beginning
txt = "50"
x = txt.zfill(10)
print(x)