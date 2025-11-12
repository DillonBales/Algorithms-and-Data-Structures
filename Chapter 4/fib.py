answers = {}
def fib(n):
    if n == 0:
        return 1
    elif n == 1:
        return 1
    elif n in answers:
        return answers[n] #Checks to see if the calculation has already been done
    else:
        a = fib(n-1) + fib(n-2)
        answers[n] = a #Put the answer in memory so that it doesn't have to do it again
        return a

for i in range(101):   
    print(fib(i))