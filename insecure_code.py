# Insecure Code Example


import sqlite3


# 1. Hardcoded Password

password = "admin123"


# 2. SQL Injection Vulnerability

username = input("Enter username: ")

connection = sqlite3.connect("users.db")

cursor = connection.cursor()


query = "SELECT * FROM users WHERE username='" + username + "'"


cursor.execute(query)


result = cursor.fetchall()


print(result)



# 3. Weak Input Validation

age = input("Enter age: ")

print("User age:", age)