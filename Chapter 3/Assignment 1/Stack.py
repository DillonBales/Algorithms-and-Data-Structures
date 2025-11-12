from Node import Node

class Stack:
    """Stack implementation using Nodes"""

    def __init__(self):
        """Create new stack"""
        self.top = None 

    def __str__(self):
        """Returns a string representation of the stack, for example [a, b, c]"""
        #The newest item is at the left
        my_list = []
        tmp = self.top
        while tmp != None:
            my_list.append(str(tmp))
            tmp = tmp.next
        return ('[%s]' % ', '.join(my_list))

    def push(self, item):
        """Add an item to the stack"""
        tmp = Node(item)
        tmp.next = self.top
        self.top = tmp
        
    def pop(self):
        """Removes and returns an item from the stack"""
        #if there are no more items, a ValueError should be raised
        tmp = self.top
        if self.top == None:
            raise ValueError("There is nothing left")
        else:
            self.top = self.top.next
        return str(tmp)

    def is_empty(self):
        """Check if the stack is empty"""
        return self.top == None

    def peek(self):
        """Get the value of the top item in the stack"""
        #if there are no more items None should be returned
        if self.top == None: 
            return None
        return str(self.top)

    def size(self):
        """Get the number of items in the stack"""
        cnt = 0
        tmp = self.top
        while tmp != None:
            tmp = tmp.next
            cnt += 1
        return cnt
             

s = Stack()
s.push("Hello")
s.push("World")
print(s.peek())
print(s)
print(s.size())
s.pop()
print(s.peek())
s.pop()
print(s.peek())
print(s.is_empty())

