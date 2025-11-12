from Stack import Stack
from Stack_With_List import Stack_With_List
import time
import random

s = Stack()
sl = Stack_With_List()

def test1():
    start = time.time()
    for i in range(1000):
        s.push(random.randint(1,10))
    for i in range(1000):
        s.pop()
    end = time.time()
    return end - start

def test2():
    start = time.time()
    for i in range(1_000):
        sl.push(random.randint(1,10))
    for i in range(1_000):
        sl.pop()
    end = time.time()
    return end - start

def test3():
    start = time.time()
    for i in range(10_000):
        s.push(random.randint(1,10))
    for i in range(10_000):
        s.pop()
    end = time.time()
    return end - start

def test4():
    start = time.time()
    for i in range(10_000):
        sl.push(random.randint(1,10))
    for i in range(10_000):
        sl.pop()
    end = time.time()
    return end - start

def test5():
    start = time.time()
    for i in range(100_000):
        s.push(random.randint(1,10))
    for i in range(100_000):
        s.pop()
    end = time.time()
    return end - start

def test6():
    start = time.time()
    for i in range(100_000):
        sl.push(random.randint(1,10))
    for i in range(100_000):
        sl.pop()
    end = time.time()
    return end - start

def test7():
    start = time.time()
    for i in range(1_000_000):
        s.push(random.randint(1,10))
    for i in range(1_000_000):
        s.pop()
    end = time.time()
    return end - start

def test8():
    start = time.time()
    for i in range(1_000_000):
        sl.push(random.randint(1,10))
    for i in range(1_000_000):
        sl.pop()
    end = time.time()
    return end - start

print(f"Stack 1,000 items:{test1():10.5f} milliseconds")
print(f"Stack List 1,000 items:{test2():10.5f} milliseconds")
print(f"Stack 10,000 items:{test3():10.5f} milliseconds")
print(f"Stack List 10,000 items:{test4():10.5f} milliseconds")
print(f"Stack 100,000 items:{test5():10.5f} milliseconds")
print(f"Stack List 100,000 items:{test6():10.5f} milliseconds")
print(f"Stack 1,000,000 items:{test7():10.5f} milliseconds")
print(f"Stack List 1,000,000 items:{test8():10.5f} milliseconds")


