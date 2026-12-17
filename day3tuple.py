#Lesson 2: Tuple Methods
#First, remember what a tuple is:
#- Written using parentheses ().
#- Ordered.
#- Immutable (cannot change its elements).
#- Allows duplicate values.
#- Can contain different data types

#count() – Count how many times an element appears
numbers = (10, 20, 10, 30, 10, 40)

#print(numbers.count(10))

numbers=(10,20,30,40,10,20,20,20,20,20,20,20,20,20)

#print(numbers.count(20))

name=("John", "Jane", "Doe", "John", "Doe")
#print(name.count("John"))

fruits = ("Apple", "Mango", "Apple", "Banana")

#print(fruits.count("Apple"))

#2. index() – Find the position of an element

numbers = (10, 20, 30, 40, 50)

print(numbers.index(30))

fruits = ("apple", "mango", "banana", "graps", "orange", "guava", "gooseberry", "kiwi")

#print(fruits.index("kiwi"))
