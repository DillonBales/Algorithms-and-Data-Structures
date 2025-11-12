def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

for i in range(15):
    print("Factorial of {0} is {1}".format(i,factorial(i)))
