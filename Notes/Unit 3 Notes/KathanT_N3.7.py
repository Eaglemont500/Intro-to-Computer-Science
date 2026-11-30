## Encapsulation

## Organizes code by hiding details inside of a function.
## User only needs to know how to implement the function.

## Area of a circle

## Without Encapsulation
pi = 3.14
radius = 5
area = pi * (radius ** 2)

print(area)

## With Encapsulation
def area_of_circle(radius):
    pi = 3.14
    area = pi * (radius ** 2)
    return area

result = area_of_circle(5)
print(result)

## Use return when you want to give a number back
## Use print when you just want to display something


## Recursion
## Repeats, uses function itself to repeat steps

## Countdown of numbers
def countdown(n):
    if n == 0:
        print("Blast off!")
    else:
        print(n)
        countdown(n - 1)    ## Recursive step

countdown(3)

## What happens?
## Start with n = 3
## 3 is not equal to zero, so continue to else
## prints 3, then function is called with 3-1 (2)
## 2 is not equal to zero, so continue to else
## prints 3, then function is called with 2-1 (1)
## 1 is not equal to zero, so continue to else
## prints 1, then function is called with 1-1 (0)
## 0 is equal to zero, so prints "Blast off!"


## Factorial
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(52))

## Fibonacci Sequence
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(10))

## Multiply "the Old fashioned way"

## Recursive step required
## Can not use * operation
def multiply(a, b):
    if b == 0:
        return 0
    else:
        return a + multiply(a, b-1)
        

print(multiply(4,3))

## Sum of even numbers from 2 to n.
def sum_even(n):
    if n < 2:
        return 0
    if n % 2 != 0:
        n -= 1
    return n + sum_even(n - 2)

print(sum_even(7))