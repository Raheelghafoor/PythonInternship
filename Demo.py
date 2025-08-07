print("Hello World!")

name= "Hello World"
print(name)

name= "Hello World"
print(f"{name}")

print("{first} {last}".format(first="Hello", last="World!"))

name1= "Hello"
name2= "World!"
result=(name1+ " "+ name2)
print(result)

greeting="""Hello World!"""
print(greeting)

num1=(44,65,77,66)
total= sum(num1)
print(total)

list=['Talha','Tech','Genius','bad','great']
list_to_check = 'Talha'
if list.count (list_to_check)== 1:
    print("Yes it exists")
 
num=66
num2=[1,2,44,44,55,66,66,66]
print(num2.count(num))

orignallist=[1,1,1,1,1,1,3,3,4,5,6,7,8,9]
OUTPUT= set(orignallist)
print("These are orignal values", orignallist)
print("These are unique values:", OUTPUT)

#Display numbers in ascending order
num3=(1,0,5,4,6,7,8,9,10)
num4= sorted(num3)
print(num4)

username= "Talha"
print("Hello", username)

integer1= 23
integer2= integer1 **2
print(integer2)

num= 23
if num % 2==0:
    print("True, It is even")
else : print("False, It is not even")

list= [1,3,4,5567,5776]
total= sum(list)
print(total)

list= [1,3,4,5567,5776]
maximum= max(list)
print(maximum)


a=0
b=1
count=0
print("Fibonacci Numbers:")
while count<34:
    print(a)
    c=a+b
    a=b
    b=c
    count= count+1
    
#Check Prime number

num5 = 5

if num5 > 1:
    for i in range(2, num5):
        if num5 % i == 0:
            print(f"It is not a prime number, {num5}")
            break
    else:
        print(f"It is a prime number, {num5}")

       
num6=20
for i in range(1,11):
    Table=(f"{num6} * {i}= {num6*i}")
    print(Table)

    #Convert Celcius to farenheight
    celcsius=41
    farenheight=(celcsius*9/5)+32
    print(f"{farenheight}= {celcsius}")

    Name= "Talha Ali"
    Age= 17
    City="Lahore"
    Dictionary = f"{Name}\n {Age}\n {City}\n"
    print(Dictionary)

    key=20
    bookkey=20
    Name= "Talha Ali"
    Age= 17
    City="Lahore"
    Dictionary = f"{Name}\n {Age}\n {City}\n"
    if key==bookkey:
        print({key}, Dictionary)
    else: print("Access Denied, Enter the Correct key")

    my_dict={
        "Talha":12,
        "Lahore":34,
        "Age":17,
    }
    for key in my_dict:
        print(key, my_dict[key])

    Name= "Talha Ali"
    Age= 17
    City="Lahore"
    Dictionary1= f"{Name}\n {Age}\n {City}\n"
    Dictionary2=Dictionary1
    print(Dictionary2)

    sentence= "Why, Why would you ask Why, when you already know Why?"
    word="Why"
    times = sentence.count(word)
    print(f"{word} appeared {times} times")

string= "IDEEEEEEEEEETTT!"
for char in set(string):
    print(char, string.count(char))

name ="Talha Ali"
parts =name.split()
print(f"Firstname", parts[0])
print(f"Last Name" , parts[1])

Firstname="Talha"
Lastname="Ali" 
Finalname= (Firstname +" "+ Lastname)
print(Finalname)

sentence="i like iphone"
title_case= sentence.title()
print(title_case)

with open("Talha.txt", "a")as file:
    file.write("Hello" "\n")
    file.write("Bye""\n")
    file.write("Talha""\n")

Password = "dfffddffff"
Username = "125533"
if Password=="drizzling2008":
    print("Password matched")
    if Username=="12345":
        print("Username matched")
    else: print("Access Denied")

a=100
b=200
operator="+"
if operator =="+":
    print(a+b)
elif operator=="-":
    print(a-b)
elif operator=="*":
    print(a*b)
elif operator=="/":
    print(a/b)

guessnum=20
if guessnum<=20:
    print(guessnum)
else: print("It is out of range")

squares=[x**2 for x in range(1,11)]
print(squares)

integer=[1,2,3,4,5,6,10,11]
even_num=(n for n in integer if n % 2==0)
print(even_num)

names=["Tom", "danny", "sam", "ben"]
scores=[1000,2000,6000,7000]  
paired= zip(names,scores)
print(list(paired))

paired=[('Talha',3000), ('Musa',4000), ('Ali',7000)]
unziped= zip(*paired)
print(names)
print(scores)

import random
names=["Tom", "danny", "sam", "ben"]
picked_name= random.choice(names)
print(picked_name)

import random
names=["Tom", "danny", "sam", "ben"]
name6= random.shuffle(names)
print(name6)

words= ["Python","is","interesting"]
sentence= "".join(words)
print(sentence)

sentence="Python is boring"
words_list= sentence.split()
print(words_list)

