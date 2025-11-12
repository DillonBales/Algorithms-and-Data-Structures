from LinkedList import LinkedList
import time
import random

SIZES = [1_000, 10_000, 100_000, 1_000_000]

def time_linkedlist_front(n):
    l = LinkedList()
    start = time.time()
    for _ in range(n):
        l.add(random.randint(1, 100))
    for _ in range(n):
        l.pop_at_position(0)
    return time.time() - start

def time_list_front(n):
    lst = []
    start = time.time()
    for _ in range(n):
        lst.insert(0, random.randint(1, 100))
    for _ in range(n):
        lst.pop(0)
    return time.time() - start


def time_linkedlist_middle(n):
    l = LinkedList()
    size = 0
    start = time.time()
    for _ in range(n):
        pos = size // 2
        l.insert(pos, random.randint(1, 100))
        size += 1
    for _ in range(n):
        pos = size // 2
        l.pop_at_position(pos)
        size -= 1
    return time.time() - start

def time_list_middle(n):
    lst = []
    start = time.time()
    for i in range(n):
        pos = len(lst) // 2
        lst.insert(pos, random.randint(1, 100))
    for i in range(n):
        pos = len(lst) // 2
        lst.pop(pos)
    return time.time() - start


def time_linkedlist_end(n):
    l = LinkedList()
    start = time.time()
    for _ in range(n):
        l.append(random.randint(1, 100))
    for _ in range(n):
        l.pop()
    return time.time() - start

def time_list_end(n):
    lst = []
    start = time.time()
    for _ in range(n):
        lst.append(random.randint(1, 100))
    for _ in range(n):
        lst.pop()
    return time.time() - start

for n in SIZES:
    print(f"LinkedList (front add/remove): {time_linkedlist_front(n):.4f} sec")
    print(f"Python list (front add/remove): {time_list_front(n):.4f} sec")

    print(f"LinkedList (middle add/remove): {time_linkedlist_middle(n):.4f} sec")
    print(f"Python list (middle add/remove): {time_list_middle(n):.4f} sec")

    print(f"LinkedList (end add/remove): {time_linkedlist_end(n):.4f} sec")
    print(f"Python list (end add/remove): {time_list_end(n):.4f} sec\n")
