from Node import Node

class Queue:
    """Queue implementation using Nodes"""

    def __init__(self):
        """Create new queue"""
        self.head = None
        self.tail = None

    def __str__(self):
        """Returns a string representation of the queue, for example [a, b, c]"""
        my_list = []
        tmp = self.head
        while tmp != None:
            my_list.append(str(tmp))
            tmp = tmp.next
        return ('[%s]' % ', '.join(my_list))

    def enqueue(self, item):
        """Add an item to the queue"""
        tmp = Node(item)
        if self.is_empty():
            self.head = tmp
            self.tail = tmp
        else:
            self.tail.next = tmp
            self.tail = tmp

    def dequeue(self):
        """Removes and returns an item from the queue"""
        #if there are no more items, a ValueError should be raised
        tmp = self.head
        if self.head == None:
            raise ValueError("There is nothing left")
        else: 
            self.head = self.head.next
        return str(tmp)


    def is_empty(self):
        """Check if the queue is empty"""
        return self.head is None

    def peek(self):
        """Get the value of the first item in the queue"""
        #if there are no more items None should be returned
        if self.head == None: 
            return None
        return str(self.head)

    def size(self):
        """Get the number of items in the queue"""
        cnt = 0
        tmp = self.head
        while tmp != None:
            tmp = tmp.next
            cnt += 1
        return cnt

# q = Queue()
# q.enqueue("Hello")
# q.enqueue("World")
# print(q)
# print(q.peek())
# print(q.size())
# print(q.is_empty())
# q.dequeue()
# print(q)
# q.dequeue()
# print(q)
# print(q.is_empty())