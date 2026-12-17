#Python Conditional Statements
#1. What are Conditional Statements?
#Conditional statements allow Python to make decisions based on whether a condition is True or False.
#For example:
#- If you are 18 or older, you can vote.
#- If you pass an exam, you are successful.
#- Otherwise, you fail.

#Python uses conditional statements to make these decisions.

#2. The if Statement
#The if statement executes a block of code only when its condition is True.

#Syntax:
#if condition:
#if condition:
    #statements

#Example:
age = 22

if age >= 18:
   print("You are eligible to vote")

  #3. The if-else Statement
 # The if-else statement provides two possible paths.
# If the condition is True, the if block executes.
#If the condition is False, the else block executes.
#Syntax:
#if condition:
   # statements
#else:
    # statements

#Example:

   age = 16

if age >= 18:
    print("You are eligible to vote")
else:
   # print("You are not eligible to vote")


#example

  marks = 50
if marks >= 40: print("you are pass")
else:
 #print("you are fail")


#4. Types of Conditional Statements
#There are four common forms you should understand.

#A. Simple if
#Only one condition is checked

  marks = 80

if marks >= 40:
   # print("You passed")

   # B. if-else
#Checks a condition and chooses between two blocks

  number = 10

if number % 2 == 0:
    print("Even")
else:
    #print("Odd")

    #C. if-elif-else (Elif Ladder)
   # Used when we have multiple conditions.

    #Syntax:
    #if condition1:
    #statements

#elif condition2:
    #statements

#elif condition3:
    #statements
#else:
    #statements

    #example:



 marks = 75

if marks >= 90:
    print("Grade A+")

elif marks >= 80:
    print("Grade A")

elif marks >= 70:
    print("Grade B")

elif marks >= 60:
    print("Grade C")

else:
   # print("Fail")

    print("GRADE SECTION RUNNING")

marks = 75

if marks >= 90:
    print("Grade A+")
elif marks >= 80:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")

    
    
    #D. Nested if-else
#Nested means putting one if-else statement inside another if-else statement.
#example:
age = 22
citizenship = True

if age >= 18:
    if citizenship == True:
        print("You are eligible to vote")
    else:
        print("Citizenship required")
else:
    #print("You are too young to vote")
    #

 num1 = int(input("Enter first number: "))
 num2 = int(input("Enter second number: "))
 num3 = int(input("Enter third number: "))

 if num1 > num2:
    if num1 > num3:
        print("Greatest number:", num1)
    else:
        print("Greatest number:", num3)

 else:
    if num2 > num3:
        print("Greatest number:", num2)
    else:
        print("Greatest number:", num3)

#
#The match-case Statement

#Python also provides match-case to compare a value against different patterns.

#Example:

day = 2

match day:
    case 1:
        print("Sunday")

    case 2:
        print("Monday")

    case 3:
        print("Tuesday")

    case 4:
        print("Wednesday")

    case _:
        print("Invalid day")

#Important:
#- match checks the value.
#- case defines possible matches.
#- case _ works as the default case.
#- match-case requires Python 3.10 or newer.