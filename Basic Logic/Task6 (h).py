saved_username = "admin"
saved_password = "1235"

username = input("Enter username: ")
password = input("Enter password : ")

if username == saved_username and password == saved_password :
    print("Login successful")
else:
    print("Invalid credentials")