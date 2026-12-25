'''
### 1. FizzBuzz
**Question**
Given an integer `n`, print the numbers from 1 to `n`, separated by spaces.

For multiples of 3 print `Fizz` instead of the number.

For multiples of 5 print `Buzz` instead of the number.

For multiples of both 3 and 5 print `FizzBuzz`.

**Example**
- Input: `n = 15`
- Output: `1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz`

'''


# Solution:

def fizzbuzz(n):
    """
    prints no.s from 1 to n with fizz buzz at appropriate places
    """
    for i in range(1, n+1):
        if i%3==0 and i%5==0:
            # Checking the number is divisible by both 3 and 5
            print("fizzbuzz",end=" ")
        elif i%5==0:
            # Checking the number is divisible by 5
            print("buzz",end=" " )
        elif i%3==0 :
            # Checking the number is divisible by 3
            print("fizz", end=" ")
        else:
            # Printing the number itself
            print(i,end=" " )

num = int(input("Enter a number: "))

ans = fizzbuzz(num)



"""
### 2. Leap Year Check
**Question**
Given a year as an integer, return `True` if it is a leap year, otherwise `False`.

A year is a leap year if it is divisible by 4, except years divisible by 100, 
which are leap years only if they are also divisible by 400.

**Example**
- Input: `year = 2024`, `1900`, `2000`
- Output: `True`, `False`, `True`
"""


def leap_year(year):
    """
    checks if the given year is a leap year
    """
    if (year%4==0 and year%100 != 0) or year%400 == 0:
        return "leap year"
    else:
        return "not a leap year"

year = int(input("enter a year: "))

ans = leap_year(year)
print(ans)


"""
### 3. Sum of Digits
**Question**
Given a non-negative integer `n`, return the sum of its decimal digits.

Solve it without converting the number to a string.

**Example**
- Input: `n = 12345`
- Output: `15`
"""

def sum_of_digits(num):
    """
    find the sum of digits of a given number
    """
    sum = 0 
    while num>0:
        digit = num%10
        sum+=digit
        num = num//10
        print(digit, sum, num)

    return sum 

val = int(input("enter a number: "))

print(sum_of_digits(val))
