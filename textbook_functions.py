#What does this do and why

def set_foo():
    foo = 'bar'

set_foo()
print(foo)

#It doesn't do anything because foo is a local variable in set_foo, and is not defined elsewhere
#It's out of scope


#What does this do and why

foo = 'bar'

def set_foo():
    foo = 'qux'

set_foo()
print(foo)

#It doesn't change the global variable of foo. The foo at the top and foo in the function are different scopes; one is local, the other is global

#Write a program that uses a multiply function to multiply two numbers and returns the result. Ask the user to enter the two numbers, then output the numbers and result as a simple equation.


print(f"{number_one} * {number_two} = {product}")

def multiply(left, right):
    return left * right

def get_number(prompt):
    my_float = float(input(prompt))
    return my_float

first = get_number("Enter a float")
second = get_number("Enter a float")
product = multiply(first, second)
print(f"{first} * {second} = {product}")

#Consider: 

def multiply_numbers(num1, num2, num3):
    result = num1 * num2 * num3
    return result

product = multiply_numbers(2, 3, 4)

#What are the:
#function name - multiply_numbers
#function arguments - 2, 3, 4
#function definition - the whole thing
#function body - everything after the definition
#function parameters - num1, num2, num3
#function invocation - multiply_numbers(2, 3, 4)
#function return value - 24
#all identifiers - multiply_numbers, num1, num2, num3, result, product

#What this code do and why?

def scream(words):
    return words + '!!!!'

scream('Yipeee')

#It doesn't output anything because there's no print statement and nothing to do with the returned value

#What this code do?
def foo(bar, qux):
    print(bar)
    print(qux)

foo('Hello')

#Nothing because one argument is missing, and this requires two

#What this code do?

def foo(bar, qux):
    print(bar)
    print(qux)

foo(42, 3.141592, 2.718)

#Same: too many arguments

#What dis code do?

def foo(first, second=3, third=2):
    print(first)
    print(second)
    print(third)

foo(42, 3.141592, 2.718)

#It prints 42, 3.141592, 2.718. The default values don't apply because we passed arguments. They would only apply if we left those arguments blank.

#What dis code do?

def foo(first, second=3, third=2):
    print(first)
    print(second)
    print(third)

foo(42, 3.141592)

#It prints 42, 3.141592, 2. The third argument wasn't provided so python goes with the default

#Whadiscodedo?

def foo(first, second=3, third=2):
    print(first)
    print(second)
    print(third)

foo(42)

#It prints 42, 3, 2

#WWDCD?

def foo(first, second=3, third=2):
    print(first)
    print(second)
    print(third)

foo()

#Error: missing argument 'first'

#What da code doin?

def foo(first, second=3, third):
    print(first)
    print(second)
    print(third)

foo(42)

#Error. Not because of a missing argument, but because cannot follow default parameter with a non-default one

#Who da identifiers?

def multiply(left, right): #multiply, left, right
    return left * right #left, right

def get_num(prompt): #get_num, prompt
    return float(input(prompt)) #prompt

first_number = get_num('Enter the first number: ') #first_number, get_num
second_number = get_num('Enter the second number: ') #second_number, get_num
product = multiply(first_number, second_number) #first_number, second_number, product, multiply
print(f'{first_number} * {second_number} = {product}') #first_number, second_number, product


#What scope?

def multiply(left, right):
    return left * right

def get_num(prompt):
    return float(input(prompt))

first_number = get_num('Enter the first number: ')
second_number = get_num('Enter the second number: ')
product = multiply(first_number, second_number)
print(f'{first_number} * {second_number} = {product}')

#multiply: global
#left, right: local
#get_num: global
#prompt: local
#float, input, print: built-in
#first_number, second_number, product = global

#Who da function names and parameters bruh?

def multiply(left, right):
    return left * right

def get_num(prompt):
    return float(input(prompt))

first_number = get_num('Enter the first number: ')
second_number = get_num('Enter the second number: ')
product = multiply(first_number, second_number)
print(f'{first_number} * {second_number} = {product}')

#Functions: multiply, get_num, print, float, input
#Parameters: left, right, prompt

#Which are functions, methods, or built-in?

def say(message):
    print(f'==> {message}')

string1 = input()
string2 = input()

say(max(string1.upper(), string2.lower()))

#say: function
#print: built-in
#input: built-in
#max: built-in
#upper() and lower(): methods



def remainders_3(numbers):
    return [number % 3 for number in numbers]

numbers_1 = [0, 1, 2, 3, 4, 5, 6]
numbers_2 = [1, 2, 4, 5]
numbers_3 = [0, 3, 6]
numbers_4 = []

print(remainders_3(numbers_1))
print(remainders_3(numbers_2))
print(remainders_3(numbers_3))
print(remainders_3(numbers_4))

#If has at least one number not divisible by 3?

def check_remainder_list(list):
    if list == []:
            return "Empty list."
    elif all(n == 0 for n in list):
        return "All divisible by n"
    elif any(n != 0 for n in list):
        return "At least one not divisible by n"
    else:
        return "Not applicable."

list_of_lists = [numbers_1, numbers_2, numbers_3, numbers_4]

for list in list_of_lists:
    print(check_remainder_list(remainders_3(list)))

#Simpler:

print(any(remainders_3(numbers_1)))     # True
print(any(remainders_3(numbers_2)))     # True
print(any(remainders_3(numbers_3)))     # False
print(any(remainders_3(numbers_4)))     # False

#A value of 0 is falsy; nonzero values like 1 and 2 are


def remainders_5(numbers):
    return [number % 5 for number in numbers]

numbers_1 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numbers_2 = [1, 2, 3, 4, 6, 7, 8, 9]
numbers_3 = [0, 5, 10]
numbers_4 = []

#Which lists have no numbers divisible by 5?
#We need to find lists with at least one nonzero value
print(all(remainders_5(numbers_1)))
print(all(remainders_5(numbers_2)))
print(all(remainders_5(numbers_3)))
print(all(remainders_5(numbers_4)))