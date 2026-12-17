
# ==========================================
# DAY 1 - PYTHON BASICS
# ==========================================


# Q1. Print Hello World
print("Hello World")


# Q2. Print your personal information
name = "Rupesh"
age = 22
favourite_team = "Sudurpaschim Royals"

print(name)
print(age)
print(favourite_team)


# Q3. Print three separate sentences
print("My name is Rupesh")
print("My favourite hobby is Cricket")
print("My learning goal is to become a Data Analyst")


# Q4. Create variables with different data types
name = "Python"
number = 100
price = 25.5
is_student = True
is_married = False

print(name, type(name))
print(number, type(number))
print(price, type(price))
print(is_student, type(is_student))
print(is_married, type(is_married))


# Q5. Create variables for your full name
first_name = "Rupesh"
middle_name = "Kumar"
last_name = "Adhikari"

full_name = first_name + " " + middle_name + " " + last_name

print(full_name)


# Q6. Predict the output
student = "Rupesh"
age = 22

print(student)
print(age)
print(type(student))
print(type(age))


# Q7. Create your favourite information
subject = "Python"
colour = "Blue"
food = "Momo"

print("Favourite Subject:", subject)
print("Favourite Colour:", colour)
print("Favourite Food:", food)


# Q8. Student information
student_name = "Rupesh"
student_age = 22
college = "ACMT"
course = "BBA"
semester = "VII"

print("Student Name:", student_name)
print("Student Age:", student_age)
print("College:", college)
print("Course:", course)
print("Semester:", semester)


# Q9. Comments

# This variable stores my name
name = "Rupesh"

# This variable stores my age
age = 22

# This variable stores my favourite cricket team
team = "Sudurpaschim Royals"

print(name)
print(age)
print(team)


# Q10. Predict the output
name = "Rupesh"
age = 22

print(name)
print(age)
print(type(name))
print(type(age))




# ==========================================
# DAY 2: ARITHMETIC OPERATORS AND TYPE CONVERSION
# ==========================================


# Q11. Add two numbers

a = 10
b = 5

print("Addition:", a + b)


# Q12. Subtract two numbers

a = 20
b = 8

print("Subtraction:", a - b)


# Q13. Multiply two numbers

a = 6
b = 4

print("Multiplication:", a * b)


# Q14. Divide two numbers

a = 20
b = 4

print("Division:", a / b)


# Q15. Find the remainder

a = 17
b = 5

print("Remainder:", a % b)


# Q16. Find the power of a number

a = 2
b = 3

print("Power:", a ** b)


# Q17. Find the floor division

a = 17
b = 5

print("Floor Division:", a // b)


# Q18. Calculate the total shopping cost

shirt = 500
shirt_quantity = 2

shoes = 2000
shoes_quantity = 1

total = (shirt * shirt_quantity) + (shoes * shoes_quantity)

print("Total Shopping Cost:", total)


# Q19. Convert string into integer

age = "22"

age = int(age)

print("My age is:", age)
print("Data type:", type(age))


# Q20. Convert different data types

a = 10
b = 5.5
c = "20"

float_value = float(a)
integer_value = int(b)
string_value = str(a)
converted_integer = int(c)

print("Integer to Float:", float_value)
print("Float to Integer:", integer_value)
print("Integer to String:", string_value)
print("String to Integer:", converted_integer)

print("Data type of float_value:", type(float_value))
print("Data type of integer_value:", type(integer_value))
print("Data type of string_value:", type(string_value))
print("Data type of converted_integer:", type(converted_integer))





# ==========================================
# DAY 3: PYTHON OPERATORS
# ==========================================


# Q21. Assignment Operators

x = 10

x += 5
print("After += :", x)

x -= 3
print("After -= :", x)

x *= 2
print("After *= :", x)

x /= 4
print("After /= :", x)

x //= 2
print("After //= :", x)


# Q22. Comparison Operators

a = 10
b = 20

print("Equal:", a == b)
print("Not Equal:", a != b)
print("Greater Than:", a > b)
print("Less Than:", a < b)
print("Greater Than or Equal:", a >= b)
print("Less Than or Equal:", a <= b)


# Q23. Compare two ages

age1 = 22
age2 = 25

print("Are ages equal?", age1 == age2)
print("Is age1 greater?", age1 > age2)
print("Is age2 greater?", age2 > age1)


# Q24. Logical AND Operator

a = 10
b = 20

print(a < b and b > 15)
print(a > b and b > 15)


# Q25. Logical OR Operator

a = 10
b = 20

print(a > b or b > 15)
print(a > b or b < 15)


# Q26. Logical NOT Operator

is_raining = True

print(not is_raining)

is_sunny = False

print(not is_sunny)


# Q27. Membership Operators

fruits = ["Apple", "Banana", "Mango", "Orange"]

print("Apple" in fruits)
print("Grapes" in fruits)

print("Grapes" not in fruits)
print("Mango" not in fruits)


# Q28. Membership Operator with Strings

name = "Rupesh Adhikari"

print("Rupesh" in name)
print("Kumar" in name)
print("Adhikari" in name)


# Q29. Identity Operators

a = [10, 20, 30]
b = a
c = [10, 20, 30]

print(a is b)
print(a is c)

print(a == c)

print(a is not c)


# Q30. More Identity Operator Practice

x = 100
y = x
z = 200

print(x is y)
print(x is z)
print(x is not z)




# ==========================================
# DAY 4: STRINGS AND GROUP DATA TYPES
# ==========================================


# Q31. Create a String

name = "Rupesh"
hobby = "Cricket"

print(name)
print(hobby)
print(type(name))


# Q32. String Indexing

name = "Rupesh"

print(name[0])
print(name[1])
print(name[2])
print(name[-1])


# Q33. String Slicing

name = "Rupesh Adhikari"

print(name[0:6])
print(name[7:15])
print(name[:6])
print(name[7:])
print(name[::-1])


# Q34. String Methods

message = "hello python"

print(message.upper())
print(message.capitalize())
print(message.title())

name = "   Rupesh   "

print(name.strip())


# Q35. Create a List

fruits = ["Apple", "Banana", "Mango", "Orange"]

print(fruits)
print(type(fruits))


# Q36. List Indexing and Slicing

fruits = ["Apple", "Banana", "Mango", "Orange"]

print(fruits[0])
print(fruits[1])
print(fruits[-1])
print(fruits[0:2])


# Q37. List Methods

fruits = ["Apple", "Banana", "Mango"]

fruits.append("Orange")
print("After append:", fruits)

fruits.insert(1, "Grapes")
print("After insert:", fruits)

fruits.remove("Banana")
print("After remove:", fruits)

fruits.pop()
print("After pop:", fruits)

fruits.sort()
print("After sort:", fruits)


# Q38. Create a Tuple

colors = ("Red", "Blue", "Green", "Yellow")

print(colors)
print(type(colors))

print(colors[0])
print(colors[-1])
print(colors[1:3])


# Q39. Create a Set

numbers = {10, 20, 30, 40, 20, 10}

print(numbers)
print(type(numbers))

numbers.add(50)
print("After add:", numbers)

numbers.remove(20)
print("After remove:", numbers)


# Q40. Set Operations

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Union:", a.union(b))
print("Intersection:", a.intersection(b))
print("Difference:", a.difference(b))


# Q41. Create a Dictionary

student = {
    "name": "Rupesh",
    "age": 22,
    "course": "BBA",
    "college": "ACMT"
}

print(student)
print(type(student))


# Q42. Access Dictionary Values

student = {
    "name": "Rupesh",
    "age": 22,
    "course": "BBA"
}

print(student["name"])
print(student["age"])
print(student["course"])


# Q43. Add and Update Dictionary Values

student = {
    "name": "Rupesh",
    "age": 22
}

student["city"] = "Kathmandu"
print("After adding:", student)

student["age"] = 23
print("After updating:", student)


# Q44. Dictionary Methods

student = {
    "name": "Rupesh",
    "age": 22,
    "course": "BBA"
}

print(student.keys())
print(student.values())
print(student.items())


# ==========================================
# CONDITIONAL STATEMENTS
# ==========================================


# Q45. Check Positive or Negative Number

number = 10

if number > 0:
    print("Positive Number")
else:
    print("Negative Number")


# Q46. Check Even or Odd Number

number = 15

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# Q47. Check Voting Eligibility

age = 22

if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")


# Q48. Find the Greater Number

a = 20
b = 10

if a > b:
    print("a is greater")
else:
    print("b is greater")


# Q49. Check Pass or Fail

marks = 75

if marks >= 40:
    print("Pass")
else:
    print("Fail")


# Q50. Grade Calculation Using Elif

marks = 85

if marks >= 90:
    print("Grade A+")
elif marks >= 80:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Fail")


# Q51. Check Positive, Negative or Zero

number = 0

if number > 0:
    print("Positive Number")
elif number < 0:
    print("Negative Number")
else:
    print("Zero")


# Q52. Check Login Details

username = "Rupesh"
password = "python123"

if username == "Rupesh" and password == "python123":
    print("Login Successful")
else:
    print("Invalid Username or Password")


# Q53. Check Weekend or Weekday

day = "Saturday"

if day == "Saturday" or day == "Sunday":
    print("Weekend")
else:
    print("Weekday")


# Q54. Simple Calculator Using If-Elif

a = 20
b = 10
operator = "+"

if operator == "+":
    print("Result:", a + b)
elif operator == "-":
    print("Result:", a - b)
elif operator == "*":
    print("Result:", a * b)
elif operator == "/":
    print("Result:", a / b)
else:
    print("Invalid Operator")


# Q55. Nested If Statement

age = 22
has_id = True

if age >= 18:
    if has_id:
        print("You can enter")
    else:
        print("Please bring your ID")
else:
    print("You are too young to enter")
