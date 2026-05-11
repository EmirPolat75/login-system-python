username = "admin"
password = "12345"

print("=== Login System ===")

entered_username = input("Enter username: ")
entered_password = input("Enter password: ")

if entered_username == username and entered_password == password:
    print("Login successful!")

else:
    print("Invalid username or password.")
