#type casting
#conversion of the data types

#basic data types
#1.int
#2. float
#3. string
#4 boolean 

name =1

num1=input("enter number 1:")
num2=input("enter number 2:")
print(type(num1))
print(type(num2))
result=num1+num2
print(result)


#int()
#float()
#str()
#bool()



#operators in python
# the symbols that performs specific operation on the operands 
# 1.Arithemetic operators=> + - * / % ** //
print(2+5)
print(10-5)
print(10*5)
print(10/5)
print(10%5)
print(10**5)
print(10//5)


#assignment operators => =, +=, -=, *=, /=, %=, **=, //=
x=5
print(x)
x+=5
print(x)
x-=5
print(x)
x*=5
print(x)
x/=5
print(x)
x%=5
print(x)
x**=5
print(x)
x//=5
print(x)


#comparison operators => < > <= >= == !=
#comparision operators always gives results in boolean values
print(5<10)
print(5>10)
print(5<=10)
print(5>=10)
print(5==10)
print(5!=10)

#logical operators and or not 


#membership operators => in, not in
#works in group data types
#xa ki xaina
#list1 = [1,2,3,4,5]
# print(1 in list1)


#Identity operstors => is, is not
#works similar to ==, !=
#==, != compares the value, is not checks the memory location 
a= [1,2,3,4,5]
b= [1,2,3,4,5]
c= [a]
#print(a is b)
#print(a==b)
#print(a is c)
#print(a==c)

#types of data types
#1. multable dataa types
#the data  types that can be modified after creation
#2. immutable data types
#the data type that cannot be modified after creation
#it can be modifed, by creating a new object

a = "25"
b = int(a)

print(b)
print(type(b))

c = float(a)
print(c)

d = str(b)
print(type(d))

print(bool(0))
print(bool(1))

shirt = 500
shirt_quantity = 2

shoes = 2000
shoes_quantity = 1

notebook = 100
notebook_quantity = 3

total = (shirt * shirt_quantity) + (shoes * shoes_quantity) + (notebook * notebook_quantity)

print("Total shopping bill:", total)