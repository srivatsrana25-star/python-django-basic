# 7. Username & password verification.

stored_username = "admin"
stored_password = "password123"

username = input("Enter username: ").strip()
password = input("Enter password: ")

if username == stored_username and password == stored_password:
    print("Login successful! Welcome,", username)
else:
    print("Invalid username or password.")
