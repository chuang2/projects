# Classify the following potential non-constant variable names as idiomatic, non-idiomatic, or illegal. 
# For the non-idiomatic and illegal names, explain your choice.
'''
index # id
CatName # non-id - no caps except in classes
lazy_dog # id 
quick_Fox # non-id
1stCharacter # illegal - no digits in beginning
operand2 # non-id
BIG_NUMBER # non-id
π # non-id (legal but non ASCII)
'''

# Classify the following potential non-constant FUNCTION names as idiomatic, non-idiomatic, or illegal. 
# For the non-idiomatic and illegal names, explain your choice.

#Note: Function and variable naming conventions are the same
'''
index # id
CatName # non-id - no caps except in classes
lazy_dog # id 
quick_Fox # non-id
1stCharacter # illegal - no digits in beginning
operand2 # non-id
BIG_NUMBER # id if constant, non-id otherwise
π # non-id (legal but non ASCII)
'''


# Same as above, but CONSTANT names
'''
index #non-id
CatName #non-id
snake_case #non-id
LAZY_DOG3 #id
1ST #illegal
operand2 #non-id
BIG_NUMBER #id
Π @non-id
'''

# Same as above, but CLASS names - PascalCase
'''
index # non-id
CatName # id
Lazy_Dog #non-id
1ST #illegal
operand2 #non-id
BigNumber3 #id
Πi #non-id
'''

# Write a program named greeter.py that greets 'Victor' three times. 
# Your program should use a variable and not hard code the string value 'Victor' in each greeting. 
# Here's an example run of the program:
'''
$ python greeter.py
Good Morning, Victor.
Good Afternoon, Victor.
Good Evening, Victor.
'''

name = "Victor"
print(f"Good Morning, {name}.")
print(f"Good Afternoon, {name}.")
print(f"Good Evening, {name}.")

# Write a program named age.py that includes someone's age and then 
# calculates and reports the future age 10, 20, 30, and 40 years from now. 
# Here's the output for someone who is 22 years old.

age = 22

print(f"In 10 years, you will be {age + 10} years old.")
print(f"In 20 years, you will be {age + 20} years old.")
print(f"In 30 years, you will be {age + 30} years old.")
print(f"In 40 years, you will be {age + 40} years old.")

# What happens with this code and why?

NAME = 'Victor'
print('Good Morning, ' + NAME)
print('Good Afternoon, ' + NAME)
print('Good Evening, ' + NAME)

NAME = 'Nina'
print('Good Morning, ' + NAME)
print('Good Afternoon, ' + NAME)
print('Good Evening, ' + NAME)

#It prints Good Morning/Afternoon/Evening with each name.
#When you reinitialize 'Nina' as NAME, Victor is no longer referenced
#Note: All caps indicates a constant, so you shouldn't reinitialize here 



#Assume you have $1,000.00 in the bank, and you've somehow managed to find a bank that pays you 5% 
# (this is a wish-fulfillment fantasy) compounded interest every year. 
# After one year, you will have $1,050 ($1,000 times 1.05). 
# After two years, you will have $1,050 times 1.05, or $1102.50. 
# Create a variable named balance that contains the amount of money 
# you will have after 5 years, then print the result. 
# Use a single expression if you can to set balance to the correct value.

starting_balance = 1000
balance = starting_balance * (1.05 ** 5)
print(balance)

#Repeat the previous question but, this time, 
#use augmented assignment to compute the final result, one year at a time.

balance = 1000.00
balance *= 1.05
balance *= 1.05
balance *= 1.05
balance *= 1.05
balance *= 1.05
print(balance)

# Assume that obj already has a value of 42 when the code below starts running. 
# Which of the subsequent statements reassign the variable? 
# Which statements mutate the value of the object that obj references? 
# Which statements do neither? If necessary, you can read the documentation.

obj = 'ABcd' #Reassign
obj.upper() #Neither
obj = obj.lower() #Reassign
print(len(obj)) #Neither
obj = list(obj) #Reassign
obj.pop() #Mutate
obj[2] = 'X' #Mutate
obj.sort() #Mutate 
set(obj) #Neither
obj = tuple(obj) #Reassign