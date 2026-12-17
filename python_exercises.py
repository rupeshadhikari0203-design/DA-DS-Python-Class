
# ==========================================
# PYTHON PRACTICAL EXERCISES
# ==========================================


# 1. CALCULATOR USING FUNCTIONS AND LOOP

def calculator():
    while True:
        print("\n===== CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "5":
            print("Calculator closed!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice!")
            continue

        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            print("Result:", num1 + num2)
        elif choice == "2":
            print("Result:", num1 - num2)
        elif choice == "3":
            print("Result:", num1 * num2)
        elif choice == "4":
            if num2 != 0:
                print("Result:", num1 / num2)
            else:
                print("Cannot divide by zero!")


# 2. MULTIPLICATION TABLE

def multiplication_table():
    number = int(input("Enter a number: "))

    for i in range(1, 11):
        print(number, "x", i, "=", number * i)


# 3. CHECK EVEN OR ODD

def even_odd():
    number = int(input("Enter a number: "))

    if number % 2 == 0:
        print("Even number")
    else:
        print("Odd number")


# 4. CHECK PALINDROME NUMBER

def palindrome():
    number = input("Enter a number: ")

    if number == number[::-1]:
        print("Palindrome number")
    else:
        print("Not a palindrome number")


# 5. LOGIN WITHOUT REGISTRATION

def simple_login():
    correct_username = "Rupesh"
    correct_password = "12345"

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == correct_username and password == correct_password:
        print("Login successful!")
    else:
        print("Invalid username or password!")


# 6. LOGIN WITH REGISTRATION

def register_login():
    print("\n===== REGISTRATION =====")

    username = input("Create username: ")
    password = input("Create password: ")

    print("Registration successful!")

    print("\n===== LOGIN =====")

    login_username = input("Enter username: ")
    login_password = input("Enter password: ")

    if login_username == username and login_password == password:
        print("Login successful!")
    else:
        print("Invalid username or password!")


# 7. PRINT EVEN NUMBERS IN A LIST

def even_numbers_list():
    numbers = [10, 15, 20, 25, 30, 35, 40, 45]

    print("Even numbers:")

    for num in numbers:
        if num % 2 == 0:
            print(num)


# ==========================================
# MAIN MENU - RUN ALL EXERCISES
# ==========================================

while True:
    print("\n===== PYTHON EXERCISES MENU =====")
    print("1. Calculator")
    print("2. Multiplication Table")
    print("3. Even or Odd")
    print("4. Palindrome")
    print("5. Simple Login")
    print("6. Registration and Login")
    print("7. Even Numbers in a List")
    print("8. Exit")

    choice = input("Choose an exercise (1-8): ")

    if choice == "1":
        calculator()

    elif choice == "2":
        multiplication_table()

    elif choice == "3":
        even_odd()

    elif choice == "4":
        palindrome()

    elif choice == "5":
        simple_login()

    elif choice == "6":
        register_login()

    elif choice == "7":
        even_numbers_list()

    elif choice == "8":
        print("Thank you for practising Python!")
        break

    else:
        print("Invalid choice! Please try again.")
