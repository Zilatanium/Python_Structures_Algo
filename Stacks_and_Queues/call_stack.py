def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)

print(factorial(4))

# factorial(4)
#  → factorial(3)
#    → factorial(2)
#      → factorial(1)
#        → factorial(0)

# Each recurisve call is pushed onto the stack
# Returning pops the stack