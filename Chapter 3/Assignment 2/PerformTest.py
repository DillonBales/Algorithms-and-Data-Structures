from Queue import Queue
from Queue_With_List import Queue_With_List
import time
import random

q = Queue()
ql = Queue_With_List()

def test1():
    start = time.time()
    for i in range(1000):
        q.enqueue(random.randint(1,10))
    for i in range(1000):
        q.dequeue()
    end = time.time()
    return end - start

def test2():
    start = time.time()
    for i in range(1_000):
        ql.enqueue(random.randint(1,10))
    for i in range(1_000):
        ql.dequeue()
    end = time.time()
    return end - start

def test3():
    start = time.time()
    for i in range(10_000):
        q.enqueue(random.randint(1,10))
    for i in range(10_000):
        q.dequeue()
    end = time.time()
    return end - start

def test4():
    start = time.time()
    for i in range(10_000):
        ql.enqueue(random.randint(1,10))
    for i in range(10_000):
        ql.dequeue()
    end = time.time()
    return end - start

def test5():
    start = time.time()
    for i in range(100_000):
        q.enqueue(random.randint(1,10))
    for i in range(100_000):
        q.dequeue()
    end = time.time()
    return end - start

def test6():
    start = time.time()
    for i in range(100_000):
        ql.enqueue(random.randint(1,10))
    for i in range(100_000):
        ql.dequeue()
    end = time.time()
    return end - start

def test7():
    start = time.time()
    for i in range(1_000_000):
        q.enqueue(random.randint(1,10))
    for i in range(1_000_000):
        q.dequeue()
    end = time.time()
    return end - start

def test8():
    start = time.time()
    for i in range(1_000_000):
        ql.enqueue(random.randint(1,10))
    for i in range(1_000_000):
        ql.dequeue()
    end = time.time()
    return end - start

print(f"Queue 1,000 items:{test1():10.5f} milliseconds")
print(f"Queue List 1,000 items:{test2():10.5f} milliseconds")
print(f"Queue 10,000 items:{test3():10.5f} milliseconds")
print(f"Queue List 10,000 items:{test4():10.5f} milliseconds")
print(f"Queue 100,000 items:{test5():10.5f} milliseconds")
print(f"Queue List 100,000 items:{test6():10.5f} milliseconds")
print(f"Queue 1,000,000 items:{test7():10.5f} milliseconds")
print(f"Queue List 1,000,000 items:{test8():10.5f} milliseconds")


