import time
import random

size1 = 1000
size2 = 100000
size3 = 1000000

list1 = list(range(size1))
dict1 = {}
for i in range(size1):
     dict1[i] = i

list2 = list(range(size2))
dict2 = {}
for i in range(size2):
     dict2[i] = i


list3 = list(range(size3))
dict3 = {}
for i in range(size3):
     dict3[i] = i

#Task 1

#Set numbers
def test1():
    start = time.time()
    for i in range(1000):
        list1[random.randint(0,999)] = 1
    end = time.time()
    return end - start

def test2():
    start = time.time()
    for i in range(1000):
        list2[random.randint(0,999)] = 1
    end = time.time()
    return end - start

def test3():
    start = time.time()
    for i in range(1000):
        list3[random.randint(0,999)] = 1
    end = time.time()
    return end - start

print("Setting Number")
print(f"List 1:{test1():10.5f} milliseconds")
print(f"List 2:{test2():10.5f} milliseconds")
print(f"List 3:{test3():10.5f} milliseconds") 

#Get numbers
def test4():
    start = time.time()
    for i in range(1000):
        x = list1[random.randint(0,999)]
    end = time.time()
    return end - start

def test5():
    start = time.time()
    for i in range(1000):
        x = list2[random.randint(0,999)]
    end = time.time()
    return end - start

def test6():
    start = time.time()
    for i in range(1000):
        x = list2[random.randint(0,999)]
    end = time.time()
    return end - start

print("Getting Number")
print(f"List 1:{test4():10.5f} milliseconds")
print(f"List 2:{test5():10.5f} milliseconds")
print(f"List 3:{test6():10.5f} milliseconds")

#Task 2

#Set numbers
def test7():
    start = time.time()
    for i in range(1000):
        dict1[random.randint(0,999)] = 1
    end = time.time()
    return end - start

def test8():
    start = time.time()
    for i in range(1000):
        dict2[random.randint(0,999)] = 1
    end = time.time()
    return end - start

def test9():
    start = time.time()
    for i in range(1000):
        dict3[random.randint(0,999)] = 1
    end = time.time()
    return end - start

print("Setting Number")
print(f"Dict 1:{test7():10.5f} milliseconds")
print(f"Dict 2:{test8():10.5f} milliseconds")
print(f"Dict 3:{test9():10.5f} milliseconds")

#Get numbers
def test10():
    start = time.time()
    for i in range(1000):
        x = dict1[random.randint(0,999)]
    end = time.time()
    return end - start

def test11():
    start = time.time()
    for i in range(1000):
        x = dict2[random.randint(0,999)]
    end = time.time()
    return end - start

def test12():
    start = time.time()
    for i in range(1000):
        x = dict3[random.randint(0,999)]
    end = time.time()
    return end - start

print("Getting Number")
print(f"Dict 1:{test10():10.5f} milliseconds")
print(f"Dict 2:{test11():10.5f} milliseconds")
print(f"Dict 3:{test12():10.5f} milliseconds")

#Task 3
#Deleting numbers
def test13():
    start = time.time()
    for i in range(1000):
        del list1[random.randint(0,len(list1)-1)]
    end = time.time()
    return end - start

testlist = list(range(0,1000))
random.shuffle(testlist)

def test14():
    start = time.time()
    a = 0
    for i in range(1000):
        del dict1[testlist[a]]
        a += 1
    end = time.time()
    return end - start

print("Deleting Numbers")
print(f"List 1:{test13():10.5f} milliseconds")
print(f"Dict 1:{test14():10.5f} milliseconds")
