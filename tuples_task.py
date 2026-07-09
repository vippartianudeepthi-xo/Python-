# example:1. Create a Tuple: Write a program that creates a tuple containing three elements: your name, your age, and your favorite color. 

# sample = ("Anudeepthi","18","pink") 
# print(sample)

# example:2. Access Tuple Elements: Write a program that creates a tuple containing the days of the week. Then, print the third element of the tuple.

# sample = ("sunday","monday","tuesday","wednesday","thursday","friday","saturday")
# print(sample[2])

# example: 3. Tuple Concatenation: Write a program that creates two tuples, onecontaining odd numbers from 1 to 5 and another containing even numbers # from 2 to 6. Concatenate these two tuples and print the result.

# t1 = (1,3,5)
# t2 = (2,4,6)
# t3 = t1 + t2
# print(t3)

#example: 4. Tuple Unpacking: Write a program that defines a tuple containing the# dimensions of a rectangle (length and width). Then, unpack this tuple into# two variables and calculate the area of the rectangle

# Tuple containing length and width
# rectangle = (10, 5)

# Unpacking the tuple
# length, width = rectangle

# Calculating the area
# area = length * width

# Printing the result
# print("Length:", length)
# print("Width:", width)
# print("Area:", area)

#example: 5. Check if an Element Exists: Write a program that checks if a given element exists in a tuple.

# numbers = (1, 2, 3, 4, 5)
# element = 3
# if element in numbers:
#     print("Element exists")
# else:
#     print("Element does not exist")

#exapmle:6.Write a Python program to generate a bill for a supermarket purchase. Theprogram should store the items and their prices in a list of tuples. It shouldthen iterate over this list to print out each item along with its price. Finally,calculate and print the total cost of all the itemsSample Input:

# List of tuples containing items and prices
# items = [("Apple", 99), ("Banana", 99), ("Milk", 49)]

# # Initialize total cost
# total = 0

# for item, price in items:
#     print(item, "-", price)
#     total = total + price

# print("Total Cost:", total)