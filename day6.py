#login register program
# Register:
#ask username and password
#login
#ask username and password in list
#login:
#ask username and password
#check all the existing creds if username and password matches
# if match login successful, else login failed

from unittest import case


credentials = []

while True:
    choice = input("Enter 1 for register, 2 for login, 3 for exit:")
    match choice:
        case "1":
         usename = input("Enter username:")
         password = input ("Enter password:")
         dict_creds = {"username":usename, "password":password}
         credentials.append(dict_creds)
         
         print(credentials)
         case "2":
         username = input("Enter username:")  
         password = input("Enter password:")    
         for cred in credentials:
            if username in cred and cred.get(username) == password:
                print("Login successful")
           else:
          print("Login failed") 
                



















          # for else
          # # if break encountered in for block, it exists from for and else block also     
          # 
          #solve the same username problem    
          # after successful login, show the ATM menu
          