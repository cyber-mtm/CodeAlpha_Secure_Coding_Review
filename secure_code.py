import sqlite3
import os


# Secure password handling

password = os.getenv("ADMIN_PASSWORD")


username = input("Enter username: ")


connection = sqlite3.connect("users.db")

cursor = connection.cursor()


# Parameterized query

query = "SELECT * FROM users WHERE username=?"

cursor.execute(query, (username,))


result = cursor.fetchall()


print(result)



# Secure input validation

while True:

    age = input("Enter age: ")

    if age.isdigit():

        print("User age:", age)

        break

    else:

        print("Invalid input")