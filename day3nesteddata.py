#1. What does Nested mean?
#Nested means putting one data structure inside another data structure.

#For example:
#- A list inside a list.
#- A list inside a dictionary.
#- A dictionary inside a list.
#- A dictionary inside another dictionary.

#2. List inside a List
#example:
students = [
    ["Rupesh", 22],
    ["Ram", 21],
    ["Hari", 23]
]

#print(students)

#To access Rupesh:
#print(students[0][0])

#Why?
#- students[0] selects the first inner list.
#- [0] selects the first element inside


#3. Dictionary inside a List
students = [
    {"name": "Rupesh", "age": 22},
    {"name": "Ram", "age": 21},
    {"name": "Hari", "age": 23}
]

#print(students[0]["name"])

#Here:
#- [0] selects the first dictionary.
#- ["name"] accesses its name value.

#4. List inside a Dictionary
student = {
    "name": "Rupesh",
    "age": 22,
    "subjects": ["Python", "Math", "English"]
}

#print(student["subjects"][0])

#5. Dictionary inside a Dictionary
student = {
    "name": "Rupesh",
    "marks": {
        "Python": 90,
        "Math": 85,
        "English": 80
    }
}

#print(student["marks"]["Python"])


#6. Practical Example for Data Analysis
#Imagine you have information about three students:

students = [
    {"name": "Rupesh", "marks": 90},
    {"name": "Ram", "marks": 85},
    {"name": "Hari", "marks": 75}
]

print(students[0]["name"])
print(students[1]["marks"])
print(students[2]["name"])

