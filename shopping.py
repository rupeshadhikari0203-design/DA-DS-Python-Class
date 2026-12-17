
#
#arithmetic operators

shirt = 500
shirt_quantity = 2

shoes = 2000
shoes_quantity = 1

notebook = 100
notebook_quantity = 3

total = (shirt * shirt_quantity) + (shoes * shoes_quantity) + (notebook * notebook_quantity)

print("Total shopping bill:", total)

#
#Assignment operators

#Assignment operators are used to assign values to variables and update those values.

#First, understand this:
x = 5
print(x)

#Operator	Example   	Meaning
#=	         x = 5	    Assign 5 to x
#+=          	x += 5	  Add 5 to x
#-=     	x -= 5	      Subtract 5 from x
#*=	           x *= 5	 Multiply x by 5
#/=       	x /= 5	      Divide x by 5
#%=	      x %= 5	      Store the remainder
#**=	   x **= 5	      Raise x to power 5
#//=	   x //= 5     	Floor divide x by 5

#example:
x = 5

x += 5
print(x)



x = 10

x -= 5
print(x)


x = 10

x += 5
print(x)

x -= 3
print(x)

x *= 2
print(x)

x = 20

x -= 5
print(x)

x *= 2
print(x)

x /= 3
print(x)