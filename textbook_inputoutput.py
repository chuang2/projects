#Exercise 1: Write a program named greeter.py. The program should ask for your name, 
# then output Hello, NAME! where NAME is the name you entered:

user_name = input('What is your name?')
print(f"Hello, {user_name}!")

#Exercise 2: Modify the greeter.py program to ask for the user's 
# first and last names separately, then greet the user with their full name.

first_name = input('First name?')
last_name = input('Last name?')

print(f"Hello, {first_name} {last_name}!")

#Write a program named age.py that asks the user to enter their age, 
#then calculates and reports the future age 10, 20, 30, and 40 years from now. 

user_age = int(input('How old are you?'))

print(f"You are {user_age} years old.")
print(f"In 10 years, you will be n{user_age + 10} years old.")
print(f"In 20 years, you will be {user_age + 20} years old.")
print(f"In 30 years, you will be {user_age + 30} years old.")
print(f"In 40 years, you will be {user_age + 40} years old.")

print(print(42))