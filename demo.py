# ========== HELLO WORLD VARIATIONS ==========
# simple print
print ("Hello, World")

# using variable
x = "Hello, World"
print (x)

# f-string
print (f"Hello, World")

# using .format
a = "Hello, World"
print ("{}".format(a))

# concatenation
a = "Hello, "
b = "World"
print (a+b)

# using multiline string
multiline_str = """Hello, 
World"""
print (multiline_str)

# using functions
def hello_function(name):
    print (f"Hello, {name}")
hello_function("Dahim")

# from a list
words = ["Hello, ", "world"]
print(" ".join(words))

# using user input
x = input("Enter your message: ")
print (x)

# using a file
with open("hello.txt", "w") as file:
    file.write("Hello, World")

with open("hello.txt", "r") as file:
    msg = file.read()
    print(msg)


# ========== PERSONAL INFO MANAGER ==========
name = input("Enter your full name: ")
age = input("Enter your age: ")
address = input("Enter your address: ")
email = input("Enter your email: ") 

print("---User Information Manager---")
print(f"Name: {name} \nAge: {age} \nAddress: {address} \nEmail: {email}")


# ========== DATA TYPE EXPLORER AND CONVERTER ==========
value = input("Enter a value: ")
print ("The original data type is", type(value))

try:
    int_value = int(value)
    print("Converted to integer")
except: 
    print("Cannot be converted to integer")
try:
    float_value = float(value)
    print("Converted to float")
except: 
    print("Cannot be converted to float")
try:
    str_value = str(value)
    print("Converted to string")
except:
    print("Cannot be converted to string")


# ========== SWAPPING DATA USING TEMP ==========
a = int(input("Enter a value: "))
b = int(input("Enter another value: "))

# before swapping
print("a is ", a)
print("b is ", b)
# swapping
temp = a
a = b
b = temp
# after swapping
print ("After swapping")
print("a is ", a)
print("b is ", b)


# ========== MULTIPLICATION TABLE OF 8 ==========
print("Multiples of 8 are:")
for x in range(1, 11):
    ans = x * 8
    print(f"8 x {x} = {ans}")


# ========== SUM OF FIRST N NATURAL NUMS ========== 
a = int(input("enter a random number: "))
ans = 0
for i in range(1,(a+1)):
   ans = ans + i
print(ans)


# ========== CHECKING FOR PALINDROME ==========
text = str(input("Enter a word or sentence: "))

# Check if it's the same when reversed
if text == text[::-1]:
    print("It's a palindrome")
else:
    print("It's NOT a palindrome")


# ========== VARIABLE SCOPE DEMONSTRATOR ==========
a = "global variable"
def outer_function():
    b = "local variable"
    def inner_function():
        c = "nested local variable"
        print(f"{a}\n{b}\n{c}")
    inner_function()
outer_function()


# ========== SIMPLE CALCULATOR USING MATCH-CASE ==========
# user input
a = int(input("Enter your first number: "))
opr = input(("Enter your operator: +, -, *, /: "))
b = int(input("Enter your second number: "))

# carrying out mathematical operations
match opr:
   case "+":
      print("Answer is", a+b)
   case "-":
      print("Answer is", a-b)
   case "*":
      print("Answer is", a*b)
   case "/":
      print("Answer is", a/b)


# ========== MEMORY ADDRESS TRACKER ==========
old_int = 20
old_float = 12.5
old_str = "Hello World"
old_list = [1, 2, 3, 4]
old_tuple = ("a", "b", "c")
old_dict = {"name": "ali", "age": 15}

# initial memory addresses
print(f"----Initial Memory Addresses----\nInteger: {id(old_int)}\nFloat: {id(old_float)}\nString: {id(old_str)}\nList: {id(old_list)}\nTuple: {id(old_tuple)}\nDictionary: {id(old_dict)}")


# modifying values
new_int = 10
new_float = 21.5
new_str = old_str.upper()
new_list = (old_list.append(5))
new_tuple = old_tuple
new_dict = (old_dict.pop("age"))

# new memory addresses
print(f"----New Memory Addresses----\nInteger: {id(new_int)}\nFloat: {id(new_float)}\nString: {id(new_str)}\nList: {id(new_list)}\nTuple: {id(new_tuple)}\nDictionary: {id(new_dict)}")


# ========== TYPE CHECKING UTILITY ==========
prompt = input("Type in a message: ")

if "." in prompt:     # how to enter h.llo as string?
    prompt = float(prompt)
elif prompt.isdigit():
    prompt = int(prompt)
elif prompt.lower() == "true":
    prompt = True
elif prompt.lower() == "false":
    prompt = False

if isinstance(prompt, bool): # checking boolean first otherwise it is classified as a subclass of integer (1/0)
    print("Your message is a boolean.")
elif isinstance(prompt, str):
    print("Your message is a string.")
elif isinstance(prompt, (int, float)):
    print("Your message is a number.")


# ========== FACTORIAL CALCULATOR ==========
num = int(input("Enter a number for its factorial: "))

answer = 1
for x in range(1, num+1):
    answer = answer * x
print("Answer is ", answer)


# ========== VARIABLE NAMING VALIDATOR ==========
word = input("Enter a word: ")

import keyword

if word.isidentifier() and not keyword.iskeyword(word):
    print(f"{word} is a valid identifier!")
elif keyword.iskeyword(word):
    print(f"{word} is a valid keyword!")
else:
    print(f"{word} is NOT a valid identifier or keyword.")


# ========== UNICODE AND ENCODING HANDLER ==========
text = input("Enter a text: ")

encoded = text.encode("utf-8")
print("Encoded is = ", encoded)
decoded = encoded.decode("utf-8")
print("Decoded is = ", decoded)

print("Unicode code points:")
for char in decoded:
    print(f"{char} = {ord(char)}")


# ========== NUMBER SYSTEM CONVERTER ==========
num = int(input("Enter a number: "))

print(f"---Binary conversions---\nBinary = {bin(num)}\nOctal = {oct(num)}\nHexadecimal = {hex(num)}")


# ========== BOOLEAN LOGIC DEMONSTRATOR ==========
import sys

a = input("Enter your first boolean value (True/False): ")
if a.lower() == "true":
    a = True 
elif a.lower() == "false":
    a = False
else:
    print("Invalid input! Please enter True or False.")
    sys.exit()

b = input("Enter your second boolean value (True/False): ")
if b.lower() == "true":
    b = True
elif b.lower() == "false":
    b = False
else:
    print("Invalid input! Please enter True or False.")
    sys.exit()

print(f"\n --- Truth Table Results ---\nA AND B  : {a and b}\nA OR B   : {a or b}\nNOT A    : {not a}\nNOT B    : {not b}\nA XOR B  : {a ^ b}")


# ========== NONE VALUE HANDLER ==========
def none_function():
    ans = input("Enter a number in whole numbers only: ")
    if not ans.isdigit():
        return None
    else:
        return"Your answer is correct!"

result = none_function()

if result is None:
    print("Invalid input. Please enter a whole number.")
else:
    print(result)


# ========== GARBAGE COLLECTION OBSERVER ==========
import gc

class MyClass:
    pass
print("Before creating objects:", gc.get_objects())

obj1 = MyClass()
obj2 = MyClass()
print("After creating objects:", gc.get_objects())

del obj1
del obj2
print("After deleting objects:", gc.get_objects())

gc.collect()
print("After forcing garbage collection:", gc.get_objects())


# ========== PERFORMANCE TIMING UTILITY ==========
import time

def builtin_sort(nums):
    return sorted(nums)

def bubble_sort(nums):
    for i in range(len(nums)):
        for j in range(1, len(nums) - 1):
            if nums[j] > nums[j + 1]:  
                nums[j], nums[j + 1] = nums[j + 1], nums[j] # shortcut for temp / swapping values
    return nums

numbers = [1, 5, 9, 4, 2, 7]

start = time.time()
print("Builtin sort result:", builtin_sort(numbers))
end = time.time()
print("Time for builtin sort:", end - start)

start = time.time()
print("Bubble sort result:", bubble_sort(numbers))
end = time.time()
print("Time for bubble sort:", end - start)


# ========== PRINT NUMBERS 1 TO 10 USING FOR LOOP ==========
for i in range(1,11):
    print(i)


# ========== PRINT EVEN NUMBERS FROM 2 TO 20 USING WHILE LOOP ==========
count = 2
while count <= 20:
    print(count)
    count += 2


# ========== PRINTING SUM OF NUMS IN LIST ==========
list = []
i = 1
sum = 0

while i <= 5:
    num = int(input("Enter a number into a list: "))
    list.append(num)   # do not assign this action to list or it will cause error
    i += 1

for x in list:
    sum += x 

print(sum)


# ========== SEARCH IN LIST ==========
name = input("Enter the name you want to search in the list: ")
search = name.capitalize()

list = ["Ali", "Amna", "Hadia", "Javaid", "Sara"]
for i in list:
    if search == i:
        print(f"Item found at index {list.index(i)}.")
        break
if search != i:
  print("Item not found.")

# second way
list = ["Ali", "Amna", "Hadia", "Javaid", "Sara"]
if search in list:
  print(f"Item found at index {list.index(search)}.")
else: 
  print("Item not found.")


# ========== COUNT OCCURRENCES IN LIST ==========
num_list = [3, 6, 3, 1, 7, 7, 4, 9, 3 , 7, 1, 3, 0, 4, 2]

num_count = int(input("Enter the number you want to count: "))
print(f"The numbers of time {num_count} appeared in thr list is {num_list.count(num_count)}")


# ========== REMOVING DUPLICATES IN LIST ==========
dup_list = []
for i in range(12):
    num = input("Enter a number for the list (duplicates allowed): ")

    if num.isdigit():  
        dup_list.append(int(num))
    else:
        print("Invalid input! Only numbers are allowed.")
print("Duplicate list = ", dup_list)

unique_list = list(set(dup_list))
print("Unique list = ", unique_list)

# ========== LIST SORT ==========
num_list = [4, 6, 3, 8, 2, 1, 9, 0, 7]
print("Original list = ", num_list)

sorted_list = sorted(num_list)
print("Sorted list = ", sorted_list)


# ========== GREET FUNCTION ==========
def greet_func(name):
    print(f"Hello, {name}!")

greet_func("Dahim")


# ========== FUNCTION WITH RETURN ==========
def numsquare(num1, num2): 
    return num1 * num2

result = numsquare(6, 4)
print (f"You answer = {result}")


# ========== EVEN NUM FUNCTION ==========
def even_func(num):
    return num % 2 = 0

num = int(input"Enter a number: ")
if even_func(num):
    print("Number is even")
else:
    print("Number is not even")


# ========== SUM OF LIST FUNCTION ==========
i = 1
num_list = []

def sum_func(numbers):  
    return sum(numbers)

while i <= 5:
    num = int(input("Enter a number into a list: "))
    num_list.append(num)
    i += 1

result = sum_func(num_list)
print(f"Sum of list = {result}")


# ========== FIND MAX FUNCTION ==========
i = 1
num_list = []

def max_func(num):
    return(max(num))

while i <= 5:
    num = int(input("Enter a number into a list: "))
    num_list.append(num)
    i += 1

result = max_func(num_list)
print(f"Maximum of list = {result}")


# ========== FIBONACCI N NUMBERS ==========
n = int(input("Enter the n number to begin the Fibonacci Sequence: "))
print("The sequence is...")
a, b = 0, 1

for i in range(n):
    print(a, end="  ")
    a, b = b, a + b 


# ========== PRIME NUMBER CHECKER ==========
def prime_func(num):
    for i in range(2, num):
        if num % i == 0:
            return("Number is NOT prime!")
        else:
            return("Number is prime!")

check_num = int(input("Enter a number to check if it is prime: "))
result = prime_func(check_num)
print(result)


# ========== MULTIPLICATION TABLE ==========
def table(num):
    result = "" 
    for x in range(1, 11):
      ans = x * num
      result += (f"{num} x {x} = {ans}\n")
    return(result)

table_num = int(input("Enter a number for its multiplication table: "))
print(f"Multiplcation table of {table_num} is...")
result = table(table_num)
print(result)


# ========== TEMPERATURE CONVERTER ==========
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

c = float(input("Enter temperature in Celsius: "))
print(f"{c}°C = {celsius_to_fahrenheit(c): }°F")

f = float(input("Enter temperature in Fahrenheit: "))
print(f"{f}°F = {fahrenheit_to_celsius(f): }°C")


# ========== DICTIONARY INFO ==========
my_info = {"name": "Dahim", "age": 17, "city": "Lahore"}
print(f"Name: {my_info['name']}\nAge: {my_info['age']}\nCity: {my_info['city']}")


# ========== DICTIONARY LOOKUP ==========
my_info = {"name": "Dahim", "age": 17, "city": "Lahore", "gender": "Female"}

key = input("Which key would you like to retrieve? ")
print(my_info.get(key.lower(), "No such key found"))


# ========== DICTIONARY LOOP ==========
my_info = {"name": "Dahim", "age": 17, "city": "Lahore"}
for key, value in my_info.items():
    print(f"{key}: {value}\n")


# ========== NESTED DICTIONARY ==========
student_info = {
    "name": "Dahim",
    "age": 17,
    "marks": {"math": 88, "science": 90, "english": 76}
}


# ========== WORD FREQUENCY COUNTER ==========
sentence = input("Enter a sentence: ")
words = sentence.split() 
word_count = {}  

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print(word_count)


# ========== CHARACTER COUNTER ==========
string = input("Enter a string: ")
char_count = {}  # empty dictionary

for char in string:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1

print(char_count)


# ========== STRING SPLIT AND JOIN ==========
text = input("Enter your full name: ")

split_name = text.split()
joined_name = "-".join(split_name)
print(joined_name)


# ========== TITLE CASE CONVERTER ==========
text = input("Enter a string: ")

title_case = text.title()

print("Title Case:", title_case)


# ========== PASSWORD MASKING ==========
import getpass

password = getpass.getpass("Enter your password: ")
print("You entered:", password)


# ========== FILE WRITE ==========
with open("myfile.txt", "w") as file:
    file.write("line 1\n")
    file.write("line 2\n")
    file.write("line 3\n")


# ========== FILE READ ==========
with open("myfile.txt", "r") as file:
    print(file.read())


# ========== FILE APPEND ==========
with open("myfile.txt", "a") as file:
    file.write("\nThis is a new line.")


# ========== LOGIN SYSTEM ==========
users = {
    "amna": "1234",
    "ali": "abcd",
    "saad": "pass123"
}

username = input("Enter username: ")
password = input("Enter password: ")

if username in users and users[username] == password:
    print("Login successful!")
else:
    print("Invalid username or password.")


# ========== CALCULATOR WITH FUNCTIONS ==========
### defining addition function
def add_func(num1,num2):
  # returning the added numbers
  return num1+num2

### defining subtraction function
def subtract_func(num1,num2):
  # returning the subtracted numbers
  return num1-num2

### defining multiplication function
def multiply_func(num1,num2):
  # returning the multiplied numbers
  return num1*num2

### defining division function
def divide_func(num1,num2):
  # error handling for division with 0
  if num2 == 0:
    return ("Error! Number cannot be divided by 0!")
  # returning the divided numbers
  return num1/num2

### function usage

# get user input for numbers
num1_input = input("Enter your first number: ")
num2_input = input("Enter your second number: ")

# ensure inputs are numbers
if num1_input.isdigit() and num2_input.isdigit():
    num1 = int(num1_input)
    num2 = int(num2_input)

    # get operator from user
    opr = input("Enter your operator (+, -, *, /): ")
    while opr not in ["+", "-", "*", "/"]:
        print("Invalid operator! Use only +, -, *, /")
        opr = input("Enter your operator again: ")

    # perform operation
    if opr == "+":
        result = add_func(num1, num2)
    elif opr == "-":
        result = subtract_func(num1, num2)
    elif opr == "*":
        result = multiply_func(num1, num2)
    elif opr == "/":
        result = divide_func(num1, num2)

    # display result
    print(result)


# ========== NUMBER GUESSING GAME ==========
import random

final = random.randint(1, 20)
print("Enter a number between 1 and 20 to guess my number. You have 5 tries!")

for i in range(1, 6):  
    num = int(input("Your guess: "))

    if num == final:
        print("You guessed correct! The number was", final)
        break
    elif num < final:
        print("higher...")
    else:
        print("lower...")

# If not guessed in 5 tries:
if num != final:
    print("Out of tries! The number was", final)


# ========== LIST COMPREHENSION ==========
square = [x**2 for x in range(1,11)]
print(square)


# ========== FILTER EVEN NUMBERS ==========
num_list = [2, 66, 3, 5, 4, 1, 8, 22, 18, 7]
even_list = [num for num in num_list if num % 2 == 0]
print(even_list)


# ========== CONVERT LIST TO DICT ==========
names = ["Ali", "Maham", "Maria"]
scores = [78, 83, 92]
final_dict = dict(zip(names, scores))
print(final_dict)


# ========== ZIP FUNCTION ==========
names = ["Ali", "Maham", "Maria"]
scores = [78, 83, 92]
final = zip(names, scores)
print(final)


# ========== UNZIP LIST OF TUPLES ==========
tuple_list = [("Ali", 15), ("Maham", 20), ("Maria", 17)]
names, ages = zip(*tuple_list)
print(names)  
print(ages)


# ========== RANDOM CHOICE ==========
import random
student = ["Ayesha", "Maham", "Alia", "Zara"]
random_element = random.choice(student)
print(random_element)


# ========== SHUFFLE LIST ==========
import random
student = ["Ayesha", "Maham", "Alia", "Zara"]
random.shuffle(student)
print(student)


# ========== LIST TO STRING ==========
words = ["This", "is", "a", "list", "of", "words."]
sentence = " ".join(words)
print(sentence)


# ========== STRING TO LIST ==========
sentence = "This is a sentence"
words = sentence.split()
print(words)

