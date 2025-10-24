# print("Today is have to which is prime NO")

# input_number = int(input("Enter a number: "))

# if input_number > 1:
#     for i in range(2, int(input_number**0.5) + 1):
#         if (input_number % i) == 0:
#             print(f"{input_number} is not a prime number")
#             break
#     else:
#         print(f"{input_number} is a prime number")


# user login system and singup system



def take_input(usee):
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    return username, password

def signup():
    username, password = take_input()
    confirm_password = input("Confirm your password: ")

    if password == confirm_password:
        print("Signup successful!")
    else:
        print("Passwords do not match. Signup failed.")

    return username, password

def login(username, password):
    if username == "admin" and password == "admin123":
        print("Login successful!")
    else:
        print("Invalid username or password.")


def main():
    username, password = signup()
    login(username, password)