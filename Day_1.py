print("hello world")
print("my name is mahipal")
print("i want to become a data Scientist")

print(10)
print(20 + 50)
print("20")
print("40+30")

## day 1 practice

print("Mahipal Singh Parmar")
print("Chartered Institute Of Technology")
print(100+200)
print(500-250)
print("I want to become a IAS officer and join in SDM position and I am do the b tech in computer science and in collage life a become a Data Scienctist and machine learning engineering")

print("Mahipal Singh Parmar")
print("My age is 20")
print("My collage name is CIT")
print("My branch is Computer Science and Engineering")
print("i want to become a SDM in my life fisrt stage")


# Home work 

print("1. Python एक Programming Language है या Operating System?")
print("Python is programming language")
print("2. Python में print() Function का क्या काम है?")
print("in python use of print() for the display th any message and values on tha screen")
print("3. print(50 + 50) का Output क्या आएगा?")
print("50+50 : ", 50+50)



print("1. Python में print() के अंदर दो अलग-अलग messages कैसे Print करेंगे?")
print("for the print two different message in single print() the we use the comma (,)")
print("2. print(25 * 4) का Output क्या आएगा?")
print("25*4 : ", 25*4)
print("print(100 / 5) का Output क्या आएगा?")
print("100/5 : ", 100/5)
#print("4. print("Python" + "Programming") का Output क्या आएगा?")
print("Python" + "Programming")
print("My name is mahipal singh parmar\nCSE\nSDM")


# Notes :-

""" Python Collections (Arrays)
There are four collection data types in the Python programming language:

List is a collection which is ordered and changeable. Allows duplicate members.
Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
Set is a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
Dictionary is a collection which is ordered** and changeable. No duplicate members.
*Set items are unchangeable, but you can remove and/or add items whenever you like.

**As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.  """

# Access Tuple Items
''' You can access tuple items by referring to the index number, inside square brackets: '''


# Check if Item Exists
''' To determine if a specified item is present in a tuple use the in keyword: '''
thistuple = ("mango","orange","banana")
if "orange" in thistuple :
    print("yes")

else :
    print("NO")


# Python - Update Tuples

''' Tuples are unchangeable, meaning that you cannot change, add, or remove items once the tuple is created. 

But there are some workarounds. '''

# Change Tuple Values
''' Once a tuple is created, you cannot change its values. Tuples are unchangeable, or immutable as it also is called.

But there is a workaround. You can convert the tuple into a list, change the list, and convert the list back into a tuple. '''

thistuple = ("mahipal" , "singh" , "parmar")
y = list(thistuple)
y[2] = "Sodha"

thistuple = tuple(y)
print(thistuple)


#Add Items

''' Since tuples are immutable, they do not have a built-in append() method, but there are other ways to add items to a tuple.

1. Convert into a list: Just like the workaround for changing a tuple, you can convert it into a list, add your item(s), and convert it back into a tuple. '''

thistuple1 = ("apple" , "banana" , "mango")
y = list(thistuple1)
y.append("orange")
thistuple1 = tuple(y)
print(thistuple1)

''' 2. Add tuple to a tuple. You are allowed to add tuples to tuples, so if you want to add one item, (or many), create a new tuple with the item(s), and add it to the existing tuple: '''

thistuple2 = ("apple" , "banana" , "maggy")
y = ("eag" ,)

thistuple2 += y

print(thistuple2) 

# Remove Items
 
''' Note: You cannot remove items in a tuple.

Tuples are unchangeable, so you cannot remove items from it, but you can use the same workaround as we used for changing and adding tuple items: '''

thistuple3 = ("apple", "banana", "cherry")
y = list(thistuple3)
y.remove("apple")
thistuple3 = tuple(y)
print(thistuple3)


''' Or you can delete the tuple completely:

Example
The del keyword can delete the tuple completely: '''

# thistuple5 = ("apple", "banana", "cherry")
# del thistuple5
# print(thistuple5) #this will raise an error because the tuple no longer exists


# Python - Unpack Tuples

''' Unpacking a Tuple
When we create a tuple, we normally assign values to it. This is called "packing" a tuple: ''' 

''' Example :
Packing a tuple: '''

fruits = ("apple", "banana", "cherry")

''' But, in Python, we are also allowed to extract the values back into variables. This is called "unpacking": '''

# Example :
#Unpacking a tuple: 

fruits = ("apple", "banana", "cherry")

(a, b, c) = fruits

print(a)
print(b)
print(c)


#Using Asterisk*

''' If the number of variables is less than the number of values, you can add an * to the variable name and the values will be assigned to the variable as a list:

Example
Assign the rest of the values as a list called "red": '''

fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")

(green, yellow, *red) = fruits

print(green)
print(yellow)
print(red)

''' If the asterisk is added to another variable name than the last, Python will assign values to the variable until the number of values left matches the number of variables left. '''

# Example
''' Add a list of values the "tropic" variable: '''

fruits = ("apple", "mango", "papaya", "pineapple", "cherry")

(green, *tropic, red) = fruits

print(green)
print(tropic)
print(red)