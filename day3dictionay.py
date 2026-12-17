#dictionary method 
#1. What is a Dictionary?
# A dictionary stores data in key-value pairs.

#Example:
student = {
    "name": "Rupesh",
    "age": 22,
    "course": "Data Analysis"
}

print(student)

#here:
#"name" is a key.
#"Rupesh" is its value.
#"age" is a key.
#22 is its value.
#"course" is a key.
#"Data Analysis" is its value.  

#Important Dictionary Methods

#A. keys() – Get all keys

student = {"name": "Rupesh", "age": 22}

print(student.keys())

#B. values() – Get all values
print(student.values())

print(student.items())

print(student.get("name"))

print(student.get("name"))