# python loops
#A loop is used to execute a block of code multiple times.
#Python has two main types of loops:
#1. for loop
#2. while loop
#For loop
#A for loop is generally used when we know how many times we want to repeat something or when we want to go through items in a sequence.
#Syntax:
#for iterator in iterable:
    # code to execute

#Let's understand the terms:
#- Iterator: A variable that stores the current value during each iteration.
#- Iterable: A collection or sequence that we can loop through, such as a list, tuple or string.
#- Iteration: One complete cycle of a loop.

#Example:
fruits = ["apple", "mango", "banana"]

for fruit in fruits:
    #print(fruit)

    #Example 1: Loop through a list

    fruits = ["apple", "mango", "banana"]

for fruit in fruits:
   # print(fruit)

   #Example 2: Using range()
   #range() generates a sequence of numbers.

   #range(start, stop, step)

#- start: Starting number (included).
#- stop: Ending limit (excluded).
#- step: How much to increase or decrease each iteration.

#Example:
 for i in range(2, 15, 2):
    #print(i)
    #explanation: here 2 is starting number, 15 is ending limit and 2 is step which means it will print even numbers from 2 to 14.
    #START
#Where should counting begin?
#2
#The first number is 2.


  #STOP
#Where should counting end?
#15
#Stop before reaching 15. It is not included.


   #STEP
#How much should the number increase?
#2
#Add 2 each time.

#4. More examples
#Example:
  for i in range(1, 6):
    #print(i)


   for i in range(1, 11, 3):
    #print(i)

#While loop
#A while loop executes repeatedly as long as its condition is True.

#Syntax:
#while condition:
# code to execute
#example:

    a = 5

while a > 0:
    print(a)
    a -= 1

#Here:
#- a > 0 checks the condition.
#- a -= 1 decreases the value of a by 1.
#- When a becomes 0, the condition becomes False and the loop stops.

#Important:
# If you don't update the variable or provide a stopping condition when needed,
#  you can create an infinite loop.