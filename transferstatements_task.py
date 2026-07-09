#excersice 1: Using break in a While Loop
# Write a Python program that takes a list of numbers as input numbers = [25, 30,20, 40, 15, 25] and prints the sum of the numbers. However, if the sum exceeds100, stop adding numbers and print "Sum exceeded 100".
# numbers = [25, 30, 20, 40, 15, 25]
# total_sum = 0
# i = 0
# while i < len(numbers):
#     total_sum += numbers[i]
#     if total_sum > 100:
#         print("Sum exceeded 100")
#         break
#     i += 1
# else:
#     print(f"The sum of the numbers is: {total_sum}")


# Exercise 2: Using continue in a For LoopWrite a Python script that uses a for loop to iterate through numbers from 1 to600. Print only the odd numbers, skipping the even ones using the continue statement
# for num in range(1, 601):
#     if num % 2 == 0:
#         continue
#     print(num)  


# Exercise 3: Using pass in conditional statements Write a Python script that checks if a number is even or odd. If the number is even, print "Even"; if odd, do nothing (use the pass statement).
# number = 10  # You can change this number to test with different values
# if number % 2 == 0:
#     print("Even")
# else:
#     pass


# excerise 4: Combining Transfer Statements Write a Python script that iterates through a list of words. If the word is "break,"exit the loop using the break statement. If the word is "skip," skip the rest of the code for the current iteration using the continue statement. For any other word,print the word.
# words = ["hello", "skip", "world", "break", "python"]
# for word in words:
#     if word == "break":
#         break
#     elif word == "skip":
#         continue
#     else:
#         print(word) 
