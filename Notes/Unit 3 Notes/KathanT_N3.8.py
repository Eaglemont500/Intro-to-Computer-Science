## Add numbers 1 to n, recursively
def add_recursively(n):
   if n <= 0:
        return 0
   return n + add_recursively(n - 1)

print(add_recursively(100))

## Exponentiate without ** recursively
def power(base, exp):
    if exp == 0:
        return 1
    prev = power(base, exp - 1)
    total = 0
    for _ in range(prev):
        total += base
    return total


print(power(4, 3))
