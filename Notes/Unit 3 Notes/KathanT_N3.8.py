## Add numbers 1 to n, recursively
def add_recursively(n):
   if n <= 0:
        return 0
   return n + add_recursively(n - 1)

print(add_recursively(100))