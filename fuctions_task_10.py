# Task 1: Add Function Write a Python function named add that takes two arguments a and b andreturns their sum.
def add(a,b):
    return a + b
result = add(2,3)
print(result)

# Task 2: Square Function Write a Python function named square that takes a number x as input and returns its square.
def square(x):
    return x*x
result = square(4)
print(result)

# Task 3: Factorial Function Write a Python function named factorial that takes a positive integer n as input and returns its factorial.
def factorial(n):
    fact = 1
    
    for i in range(1, n + 1):
        fact = fact * i

    return fact
print(factorial(5))

# Task 4: Maximum Function Write a Python function named maximum that takes a list of numbers as input and returns the maximum value in the list.
def maximum(numbers):
    return max(numbers)
print(maximum([110,13,50,20]))

# Task 5: Reverse Function Write a Python function named reverse that takes a string s as input and returns its reverse

def reverse(s):
    return s[::-1]
print(reverse("hello"))

# Task 6: Check Prime Function
# Write a Python function named is_prime that takes a positive integer n as input and returns True if n is prime, otherwise False .

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
print(is_prime(7))

# Task 7: Fibonacci Function
# Write a Python function named fibonacci that takes a positive integer n as input and returns the n th Fibonacci number

def fibonacci(n):
    a, b = 0, 1

    for i in range(n):
        a, b = b, a + b
    return a
print(fibonacci(6))

#Task 8: Palindrome Function
# Write a Python function named is_palindrome that takes a string s as input and returns True if s is a palindrome, otherwise False .

def is_palindrome(s):
    return s == s[::-1]
print(is_palindrome("madam"))

#task 9: Sum of Squares Function
# Write a Python function named sum_of_squares that takes a list of numbers as input and returns the sum of the squares of those numbers

def sum_of_squares(numbers):
    total = 0
    for num in numbers:
        total += num ** 2
    return total
print(sum_of_squares([1, 2, 3]))

#Task 10: Average Function
#Write a Python function named average that takes a list of numbers as input and returns the average value.

def average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)
print(average([10, 20, 30, 40]))