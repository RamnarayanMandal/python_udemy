# age calcultion

# age = int(input("Enter your age: "))


# if age >= 60:
#     print("You are a senior citizen.")

# elif (age >= 20 and age <= 59):
#     print("You are an adult.")

# elif (age >= 13 and age <= 19):
#     print("You are a teenager.")

# elif (age >= 0 and age <= 12):
#     print("You are a kid.")

# else:
#     print("Your entered age is not valid.")


# Movie ticket price

# from datetime import datetime

# name = input("Enter your name: ")
# age = int(input("Enter your age: "))

# ticket_price = 0

# if age >= 18:
#     ticket_price = 12

# elif (age >= 0 and age <= 17):
#     ticket_price = 8   

# else:
#     print("Your entered age is not valid.")


# current_day = datetime.now().strftime("%A")

# if current_day != "Wednesday":

#     ticket_price = ticket_price - (ticket_price *2/100)
#     print(f"Hello {name}, you got 2% discount on ticket price. Your final ticket price is ${ticket_price:.2f}")

# else:
#     print(f"Hello {name}, your ticket price is ${ticket_price:.2f}")


#Grade calculation

marks = int(input("Enter your marks: "))


if(marks >=90 and marks <=100):
 print("congulation you are sucures A grade")

elif(marks >= 80 and marks <= 89):
 print("congulation you are sucures B grade")

elif(marks>=70 and marks <=79):
 print("congulation you are sucures C grade")

elif(marks >=60 and marks<=79):
 print("congulation you are sucures D grade")

elif(marks >= 0 and marks <=59):
 print("congulation you are sucures F grade") 

else:
 print("invalied marks try agin") 
