import time
import random

def sequential_search(a_list, item):
    pos = 0

    while pos < len(a_list):
        if a_list[pos] == item:
            return True
        pos = pos + 1

    return False

def binary_search_rec(a_list, item):
    if len(a_list) == 0:
        return False
    midpoint = len(a_list) // 2
    if a_list[midpoint] == item:
        return True
    elif item < a_list[midpoint]:
        return binary_search_rec(a_list[:midpoint], item)
    else:
        return binary_search_rec(a_list[midpoint + 1 :], item)
    
def dictionary_search(dictionary, item):
    if item in dictionary:
        return True
    return False

thousand_list = []
for i in range(1000):
    thousand_list.append(i)

tenthou_list = []
for i in range(10000):
    tenthou_list.append(i)

hundthou_list = []
for i in range(100000):
    hundthou_list.append(i)

million_list = []
for i in range(1000000):
    million_list.append(i)

thousand_dict = {}
for i in range(100):
    thousand_dict[i] = i

tenthou_dict = {}
for i in range(10000):
    tenthou_dict[i] = i

hundthou_dict = {}
for i in range(100000):
    hundthou_dict[i] = i

million_dict = {}
for i in range(1000000):
    million_dict[i] = i

def test1():
    start = time.time()
    for i in range(100):
        sequential_search(thousand_list, random.randint(0,999))
    end = time.time()
    return (end - start) * 1000

def test2():
    start = time.time()
    for i in range(100):
        sequential_search(tenthou_list, random.randint(0,9999))
    end = time.time()
    return (end - start) * 1000

def test3():
    start = time.time()
    for i in range(100):
        sequential_search(hundthou_list, random.randint(0,99999))
    end = time.time()
    return (end - start) * 1000

def test4():
    start = time.time()
    for i in range(100):
        sequential_search(million_list, random.randint(0,999999))
    end = time.time()
    return (end - start) * 1000

def test5():
    start = time.time()
    for i in range(100):
        binary_search_rec(thousand_list, random.randint(0,999))
    end = time.time()
    return (end - start) * 1000

def test6():
    start = time.time()
    for i in range(100):
        binary_search_rec(tenthou_list, random.randint(0,9999))
    end = time.time()
    return (end - start) * 1000

def test7():
    start = time.time()
    for i in range(100):
        binary_search_rec(hundthou_list, random.randint(0,99999))
    end = time.time()
    return (end - start) * 1000

def test8():
    start = time.time()
    for i in range(100):
        binary_search_rec(million_list, random.randint(0,999999))
    end = time.time()
    return (end - start) * 1000

def test9():
    start = time.time()
    for i in range(100):
        dictionary_search(thousand_dict, random.randint(0,999))
    end = time.time()
    return (end - start) * 1000

def test10():
    start = time.time()
    for i in range(100):
        dictionary_search(tenthou_dict, random.randint(0,9999))
    end = time.time()
    return (end - start) * 1000

def test11():
    start = time.time()
    for i in range(100):
        dictionary_search(hundthou_dict, random.randint(0,99999))
    end = time.time()
    return (end - start) * 1000

def test12():
    start = time.time()
    for i in range(100):
        dictionary_search(million_dict, random.randint(0,999999))
    end = time.time()
    return (end - start) * 1000



print(f"Sequential 1,000 items:{test1():10.5f} milliseconds")
print(f"Sequential 10,000 items:{test2():10.5f} milliseconds")
print(f"Sequential 100,000 items:{test3():10.5f} milliseconds")
print(f"Sequential 1,000,000 items:{test4():10.5f} milliseconds")
print(f"Binary 1,000 items:{test5():10.5f} milliseconds")
print(f"Binary 10,000 items:{test6():10.5f} milliseconds")
print(f"Binary 100,000 items:{test7():10.5f} milliseconds")
print(f"Binary 1,000,000 items:{test8():10.5f} milliseconds")
print(f"Dictionary 1,000 items:{test9():10.5f} milliseconds")
print(f"Dictionary 10,000 items:{test10():10.5f} milliseconds")
print(f"Dictionary 100,000 items:{test11():10.5f} milliseconds")
print(f"Dictionary 1,000,000 items:{test12():10.5f} milliseconds")
