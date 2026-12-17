#Set Methods
#What is a Set?
#A set is a collection of unique elements. It does not allow duplicate values.

#We create a set using curly brackets {}

fruits = {"apple", "mango", "banana", "apple"}

#print(fruits)

#Important Set Methods

#A. add()
#Adds one new element to a set.

fruits = {"apple", "mango", "banana"}

fruits.add("orange")

#print(fruits)

#B. update()
#Adds multiple elements to a set.

fruits = {"apple", "mango"}

fruits.update(["banana", "orange", "grapes"])

#print(fruits)

#C. remove()
##Removes an element from a set

fruits = {"apple", "mango", "banana"}

fruits.remove("mango")

#print(fruits)

#D. discard()
#Also removes an element, but it does not give an error if the element doesn't exist.

fruits = {"apple", "mango", "banana"}

fruits.discard("orange")

#print(fruits)
fruits = {"apple", "mango", "orange", "banana"}

fruits.discard("orange")

#print(fruits)

#E. union()
#Combines two sets and removes duplicates

a = {1, 2, 3}
b = {3, 4, 5}

#print(a.union(b))

#intersection()

#Returns only the elements that exist in both sets
a = {1, 2, 3,4}
b = {3, 4, 5}

#print(a.intersection(b))