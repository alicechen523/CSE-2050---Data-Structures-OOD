class Node:
    def __init__(self, item, prev = None, link = None):
        """Initiator"""
        self.item = item
        self.prev = prev
        self.link = link
        self._head = None
        self._tail = None

    def __eq__(self, other):
        """blah"""
        return self.item == other.item

    def __repr__(self):
        """Represents a Node in a string"""
        return f"Node({self.item}, {self.prev}, {self.link})"
    
class DoublyLinkedList:
    def __init__(self, item = None, prev = None, link = None):
        """Initiator"""
        self.item = item
        self.prev = prev
        self.link = link
        self._head = None
        self._tail = None
        self._len = 0

        if item is not None:
            for x in item:
                self.add_last(x)

    def __len__(self):
        """Returns length of doubly linked list"""
        return self._len 
    
    def get_head(self):
        """Returns the head"""
        if self._head is not None:
            return self._head.item
        else:
            return None
    
    def get_tail(self):
        """Returns the tail"""
        if self._tail is not None:
            return self._tail.item
        else:
            return None

    def add_first(self, item):
        """Adds a node to the beginning of the doubly linked list"""
        new_node = Node(item)
        if self._head is None and self._tail is None:
            self._head = new_node
            self._tail = new_node
        else:
            self._head.prev = new_node
            new_node.link = self._head
            self._head = new_node
        self._len += 1

    def add_last(self, item):
        """Adds a node at the end of the linked list"""
        if self._head is None and self._tail is None:
            self.add_first(item)
        else:
            new_node = Node(item)
            self._tail.link = new_node
            new_node.prev = self._tail
            self._tail = new_node
            self._len += 1

    def remove_first(self):
        """Removes and returns the first node in linked list"""
        if self._head is None and self._tail is None:
            raise RuntimeError("Empty Doubly Linked List")
        else:
            remove = self._head.item
            self._head = self._head.link
            if self._head is None:
                self._tail = None
            self._len -= 1
            return remove
        
    def remove_last(self):
        """Removes and returns the last node in linked list"""
        if self._head is None and self._tail is None:
            raise RuntimeError("Empty Doubly Linked List")
        elif self._head == self._tail:
            return self.remove_first()
        else:
            remove = self._tail.item
            self._tail = self._tail.prev
            self._tail.link = None
        self._len -= 1
        return remove
    

