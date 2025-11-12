from Node import Node
from LinkedList import LinkedList
# Name: Dillon Bales

class LinkedListIterator:
    """An iterator for the LinkedList class"""

    def __init__(self, list):
        self.list = list
        self.current = None
        if type(self.list) is not LinkedList:
            raise ValueError("Not a linked list")

    def size_of_list(self):
        return self.list.size()

    def get_beginning_node(self):
        if self.current == None:
            self.current = self.list.head
            return self.current
        else:
            return None
            

    def get_ending_node(self):
        current = self.list.head

        if current == None:
            return None

        while current is not None:
            current = current.next

        return current

    def get_node_at_current_location(self):
        return self.current

    def advance_to_next_node(self):
        if self.current == None:
            raise IndexError("There is no next node")
        
        if self.current.next == None:
            raise IndexError("There is no next node")

        self.current = self.current.next
        return self.current
        

    def has_next_node(self):
        if self.current == None:
            return False 
        else: 
            return True

    def go_back_a_node(self):
        current = self.list.head

        while current != self.current:
            if current.next == None:
                raise IndexError("There is no previous node")
            current = current.next
        
        self.current = current

    def has_previous_node(self):
        current = self.list.head

        while current != self.current:
            if current.next == None:
                return False
            current = current.next
        
        return True
        
        