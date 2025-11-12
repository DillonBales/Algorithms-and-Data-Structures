import time

def sum_of_n_version_2(n):
    start = time.time()

    # the_sum = 0
    # for i in range(1, n + 1):
    #     the_sum = the_sum + i

    the_sum = (n*(n+1))/2

    end = time.time()

    return the_sum, end - start

def try_it(n):
    for i in range(5):
        print("Sum is %d required %10.7f seconds" % sum_of_n_version_2(n))

try_it(100)
