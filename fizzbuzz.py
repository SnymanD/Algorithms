# What is a fizz buzz?
# Fizz buzz is a simple programming problem that is often used as a coding interview question. The problem is as follows:
# Write a program that prints the numbers from 1 to 15. But for multiples of three, print "Fizz" instead of the number.
# For multiples of five, print "Buzz". For numbers which are multiples of both three and five, print "FizzBuzz".
# Author: Snyman Dhlamini
# Date: 2026-06-04

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

for number in numbers:
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)
        
# Or we can also use a range function to generate the numbers from 1 to 15:

for number in range(1, 16):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)
