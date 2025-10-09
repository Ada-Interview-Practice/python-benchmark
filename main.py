# # Beneath each comment write the code and print out the result to check it works

# '''LISTS'''

# # Create a list and assign it to a variable
# my_list = [1,2,4,6]

# # Find the length of the list
# len(my_list)

# # Append an item to the list
# my_list.append(9)



# # Find the value of an item in the list a specific index
# print(my_list[2])
# print(my_list)

# # Set the value of an item at a specific index
# my_list[4] = 8
# print(my_list)

# # Check whether an item is in the list
# print(5 in my_list)

# # Sort the list
# #in place sort, return None
# my_list.sort()
# print(my_list)
# #rentrun a new sorted list, withou change the original list 
# sorted_list = sorted(my_list)
# print(sorted_list)

# # Iterate over the list using range, printing out each element and the index
# for index in range(len(my_list)):
#     print(my_list[index])

# # Iterate over the list without using range, printing out each element
# for item in my_list:
#     print(item)

'''TUPLES'''

# Create a tuple and assign it to a variable
# my_tuple = (1,6,7)

# # Find the length of the tuple

# print(len(my_tuple))

# # Find the value of an item in the tuple a specific index
# print(my_tuple[0])

# # Check whether an item is in the tuple
# print("x" in my_tuple)

# # Iterate over the tuple using range, printing out each element and the index
# for index in range(len(my_tuple)):
#     print(my_tuple[index])
    
# # Iterate over the tuple without using range, printing out each element
# for item in my_tuple:
#     print(item)


'''STRINGS'''

# Create a string and assign it to a variable
# x = "hello"

# # Find the length of the string
# print(len(x))

# # Find the value of an character in the string a specific index
# print(x[4])
# print(x[3])

# # Check whether an item is in the string
# print("i" in x)

# # Concatenate (add) two strings together
# print(x + " " + "world!")

# Create an f-string
# print(f"{x} world!")

# # Split a string using .split
# y = "hello world!"
# new_string = y.split(" ")
# print(new_string)

# # Join a list of strings using .join
# print(", ".join(new_string))

# # Iterate over the string using range, printing out each character and the index
# for index in range(len(x)):
#     print(x[index])
    
# # Iterate over the string without using range, printing out each character
# for ch in x:
#     print(ch)

'''DICTIONARIES'''

# Create a dictionary and assign it to a variable
# my_dict = {"name":"Jessica", "grade":2, "age":8}

# # Find the length of the dictionary
# print(len(my_dict))

# # Add a new key/value pair
# my_dict["hobby"] = "drawing"
# print(my_dict)

# # Replace value for a given key
# my_dict["age"] = 9

# # Check whether a key is in the dictionary
# print( "hobby" in my_dict)

# # Iterate over keys, printing each key
# for key in my_dict:
#     print(key)

# # Iterate over over key/value pairs using .items(), printing each key and value
# for key, value in my_dict.items():
#     print(key, value)


'''SETS'''

# Create a set and assign it to a variable
# my_set = {3, 6, 8, "hi"}

# # Find the length of the set
# print(len(my_set))

# # Add a new element
# my_set.add("p")
# print(my_set)

# # Remove an element
# my_set.remove("p")
# # my_set.discard("p") works too,it won't throw an error if there is no "p" in it
# print(my_set)

# # Check whether a element is in the set
# print("p" in my_set)

# # Iterate over elements, printing each one out
# for item in my_set:
#     print(item)
# print(my_set)

'''NUMBERS'''

# Add / subtract / multiply 2 numbers
# a=3
# b=9
# add_up = a+b
# two_subtract = a-b
# two_multiply = a*b

# # Divide two numbers using normal (float) division
# print(b/a)

# # Divide two numbers using integer division
# print(b//a)
# # Find the modulo (remainder) of two numbers
# print(b%a)
# # Check whether a number is even/odd
# print(b%2 == 0)

# # Round a float down to an int
# c=6.84
# print(int(c))

'''FUNCTIONS'''

# Write a function that takes no arguments and call it
# def salut():
#     print("hello world!")
# salut()


# # Write a function that takes one or more arguments and call it
# a = 3
# b = 8
# def add_two_nums(a, b):
#     print(a+b)
# add_two_nums(a, b)

# # Write a function that returns a value. Call the function and store the return value in a variable
# def add_two_nums(a, b):
#     return a+b
# num = add_two_nums(a, b)
# print(num)

'''LOOPS'''

# # Write a while loop
# x=9
# while x>0:
#     x -=1
#     print(x)

# # Write a for loop that loops a set number of times (e.g. 10 times)
# times = 10
# for i in range(times):
#     print(i)

'''CONDITIONALS'''

# Write an if/elif/else statement
# age = 12
# if age >= 18:
#     print("You are an adult")
# elif age > 12:
#     print("You are a teenager")
# else:
#     print("You are a child")

# Write conditionals for the following operators:
# ==
# !=
# <
# >
# <=
# >=

'''NESTED DATA'''

# Write a nested list (a list of lists) and assign it to a variable
new_list = [
    ["Ava", 12, "painting"],
    ["Ben", 14, "soccer"],
    ["Cindy", 13, "reading"]
]

# Print an item at a specific position in the data structure (e.g. the item at a given row and column). HINT: row comes first, column comes second
print(new_list[0][0])
# Iterate through the nested data structure using range
for index in range(len(new_list)):
    print(new_list[index])

# Iterate through the nested data structure without using range 
for item in new_list:
    print(item)
'''REMINDER'''

# You're doing great and you got this!
