from Node import Node
class LinkedList:
    """A list of (non-sorted) items"""

    def __init__(self):
        self.head = None
        self.tail = None

    def __str__(self):
        my_list = []
        tmp = self.head
        while tmp != None:
            my_list.append(str(tmp))
            tmp = tmp.next
        return ('[%s]' % ', '.join(my_list))

    def is_empty(self):
        return self.head == None

    def add(self, item):
        temp = Node(item)
        if self.is_empty():
            self.head = temp
            self.tail = temp
        else:
            temp.next = self.head
            self.head = temp

    def size(self):
        current = self.head
        count = 0
        while current is not None:
            count = count + 1
            current = current.next

        return count

    def search(self, item):
        current = self.head
        while current is not None:
            if current.data == item:
                return True
            current = current.next

        return False

    def remove(self, item):
        current = self.head
        previous = None

        while current is not None:
            if current.data == item:
                break
            previous = current
            current = current.next

        if current is None:
            raise ValueError("item is not in the list")

        if previous is None:
            self.head = current.next
            if self.head is None:  
                self.tail = None
        else:
            previous.next = current.next
            if current == self.tail:
                self.tail = previous


    def append(self, item):
        """This method adds item to the end of the list"""
        temp = Node(item)
        if self.is_empty():
            self.head = temp
            self.tail = temp
        else:
            self.tail.next = temp
            self.tail = temp

    def index(self, item):
        """This method returns the position of item in the list or raises a ValueError"""
        current = self.head
        pos = 0

        while current is not None:
            if current.data == item:
                return pos
            current = current.next
            pos += 1
        raise ValueError("Item is not in the list")

    def insert(self, posn, item):
        """adds a new item to the list at position posn or raises a ValueError."""
        if posn < 0:
            raise ValueError("Invalid position")

        temp = Node(item)

        if posn == 0:
            self.add(item)
            return

        current = self.head
        previous = None
        index = 0

        while current is not None and index < posn:
            previous = current
            current = current.next
            index += 1

        if previous is None:
            raise ValueError("Invalid position")

        previous.next = temp
        temp.next = current

        if current is None:  
            self.tail = temp


    def pop(self):
        """removes and returns the last item in the list or raises a ValueError"""
        
        if self.is_empty():
            raise ValueError("List is empty")

        current = self.head
        previous = None

        while current.next is not None:
            previous = current
            current = current.next

        if previous is None:
            self.head = self.tail = None
        else:
            previous.next = None
            self.tail = previous

        return current.data


    def pop_at_position(self, posn):
        """removes and returns the item at position posn or raises a ValueError."""
        if self.is_empty():
            raise ValueError("List is empty")

        current = self.head
        previous = None
        index = 0

        while current is not None and index < posn:
            previous = current
            current = current.next
            index += 1

        if current is None:
            raise ValueError("Position out of range")

        if previous is None:
            # removing head
            self.head = current.next
            if self.head is None:
                self.tail = None
        else:
            previous.next = current.next
            if current == self.tail:
                self.tail = previous

        return current.data

