# this is a comment
# they are notes for you as a programmer
# comments are ignored by python
print("Hello, World!") # this line prints a message to the screen
# varaibles store information for later use
name = "Victor"  # storing a string in a variable
# string variables are normallu enclosed in quotes
age = 16      # storing an integer in a variable 
# integers are whole numbers without decimal points
height = 5.8    # storing a float in a variable
# floats are numbers with deciumal points 
is_student = True    # storing a boolean in a variable
# booleans represent True or False values
# printing the variables
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is Student:", is_student)
# concatenating strings is what we do to join
# varaibles together for display
# its representated by the + symbol
print("Hello, my name is " + name + ", I am" + str(age) +
      "years old, my height is " + str(height) + 
      "feet, and it is " + str(is_student))
# f-strings are another way to format strings
print(f"Hello, my name is {name}, I am {age} 
      years old, my height is {height} feet, and it is {is_student}")
# create five more variables of different types
city = "New York"        # string variable
temperature = 72.5       # float variable
is_raining = False       # boolean variable
num_friends = 5          # integer variable
favorite_food = "pizza"  # string variable
# print the new variables using f-strings+