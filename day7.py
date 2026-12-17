# Functions
# Function is a block of code, that performs specific task

# To define a function, we use def keyword
# def function_name(parameters(optional)):
    # Code to be executed
    
# By only defining a function doesnot works, we need to call the function
# To call a function:
# function_name(arguments(optional))

# Parameters => The variables that receives the arguments
# Arguments => Value passed to the function

# def abc():
#     print("ABC")
    
# abc()

# def sum(a,b):
#     print(a+b)

# sum(5,10)

# giving default value for parameters
# def sum(a=10,b=10):
#     print(a-b)

# sum(25,20)


# Types of arguments
# 1. Positional Arguments => The parameters receives the arguments based on their position
# 2. Keyword Arguments => We pass the arguments in key=value vair, where key = parameter.
# In keyword arguments, despite its position, the parameters receives the value assaigned

# def sum(a,b):
#     print(a-b)

# sum(b=20,a=25)


# Types of Functions

# 1. Builtin Functions
# The functions that are predefined in Python
# eg: print(), input(), append(), update() etc

# 2. User Defined Functions
# The functions defined by the programmer
# eg: sum(), abc() etc


# Non Returnable functions
# The function that do not return any value
# return keywrod is not used

# Returnable Function
# The function that returns some value
# return keyword is used

# def sum(a,b):
#     return a+b

# result = sum(5,10)
# print(result)
# Return keyword returns the value from where it is being called



# Args = Arguments. Represented by *
# Kwargs = Keyword Arguments. Represented by **

# def func(*args, **kwargs):
#     print("Args = ", args)
#     print("Kwargs = ", kwargs)

# func(1,2,3,4,5,"Ujjwal","Neupane", "Hi","Hello", a=10, b=20, c=27, d="ABC")


[{'Ujjwal': 'Ujjwal123'}, {'Ram': 'Ram123'}, {'Shyam': 'Shyam123'}, {'Laxmi': 'Laxmi123'}]

credentials = [{'Ujjwal': 'Ujjwal123'}, {'Ram': 'Ram123'}, {'Shyam': 'Shyam123'}, {'Laxmi': 'Laxmi123'}]

def operation(method):
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    if method=="register":
        dict_creds = {username:password}
        # dict_balance = {username:0}
        dict_creds = {"username":username, "password":password}
        credentials.append(dict_creds)
        print(credentials)
    else:
        for cred in credentials:
            # if username in cred and cred.get(username)==password:
            if cred.get("username")==username and cred.get("password")==password:
                print("Login SUccessfull")
                break
            # while True:
            #     choice_atm = input("Enter 1 to view balance, 2 to add balance, 3 to withdraw balance, 4 to exit: ")
            #     match choice_atm:
            #         case '1':
            #             pass # view balance
            #         case '2':
            #             pass # add balance
            #         case '3':
            #             pass # withdraw balance
            #         case '4':
            #             break
            #         case _:
            #             print("Invalid Input")
        else:
            print("Login Failed")
    

while True:
    choice = input("Enter 1 for register, 2 for login, 3 for exit: ")
    match choice:
        case '1':
            operation('register')
        case '2':
            operation("login")
        case '3':
            print("Thank you")
            break
        case _:
            print("Invalid Input")
