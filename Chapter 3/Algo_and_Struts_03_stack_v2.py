from Algo_and_Struts_03_stack import Stack
import time

class Stack_v2(Stack):
    """Stack implementation but adding things to the front"""

    def __init__(self):
        """Create new stack"""
        Stack.__init__(self)

    def push(self, item):
        """Add an item to the stack"""
        #self._items.append(item)
        self._items.insert(0, item)

    def pop(self):
        """Remove an item from the stack"""
        #return self._items.pop()
        return self._items.pop(0)

    def peek(self):
        """Get the value of the top item in the stack"""
        # return self._items[-1]
        return self._items[0]

def time_it(stack):
    start = time.time()
    for i in range(100_000):
        stack.push(i)
    for i in range(100_000):
        stack.pop()
    end = time.time()
    return end-start

a = Stack()
b = Stack_v2()
print("Adding to end Time:", time_it(a))
print("Adding to front Time:", time_it(b))

