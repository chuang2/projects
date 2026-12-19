# Use concatenation to create your full name from your first and last names. 
# The new string should contain your first name, a space, and your last name. 
# For example, if your name is John Doe, you should combine 'John' and 'Doe' to get 'John Doe'.


first = "Chazz"
last = "Billjoe"

full_name = first + ' ' + last

print(full_name)

'''
This question may be a little challenging if your math skills are rusty. 
Don't be afraid to take advantage of the hints. Try your best to solve the problem, 
but don't feel compelled to complete it if you become frustrated.
Use the REPL and the arithmetic operators to extract the individual digits of 4936:
'''

number = 4936

ones = int(str(number)[-1])
tens = int(str(number)[-2])
hundreds = int(str(number)[-3])
thousands = int(str(number)[-4])

print(ones)
print(tens)
print(hundreds)
print(thousands)

#Ok, doing it with math:

ones = number % 10
number = number // 10

tens = number % 10
number = number // 10

hundreds = number % 10
number = number // 10

thousands = number % 10


print(ones)
print(tens)
print(hundreds)
print(thousands)


#What does the following code do? Why?

print('5' + '10')

# It prints '510' because 5 and 10 are strings, not numbers

#Refactor the code from the previous exercise to use coercion to print 15 instead.

print(int('5') + int('10'))

# Will an error occur if you try to access a list element with an index 
# greater than or equal to the list's length? For example:

foo = ['a', 'b', 'c']
print(foo[3])      # will this result in an error?

#Yes, an error will occur - list index out of range. The range goes from 0 to length - 1.


# To what value does the following expression evaluate?

'foo' == 'Foo'

#False

#What will the following code do? Why?

#int('3.1415')

# It throws an error, specifically a ValueError, because Python can't coerce it to an integer

#To what value does the following expression evaluate?

'12' < '9'

#True, because these are strings, and 1 comes before 9

