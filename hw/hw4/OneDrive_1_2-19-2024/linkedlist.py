class Node:
    def __init__(self, item, link = None):
        """Initializes a Node object"""
        self.item = item
        self.link = link
        self._head = None
        self._tail = None
    def __eq__(self, other):
        """Returns True iff self and other have the same item, regardless of their links"""
        return self.item == other.item

    def __repr__(self):
        """Returns a string representation of the Node"""
        if self.link is None:
            return f"Node({self.item})"
        return f"Node({self.item}, {self.link})"
    

class LinkedList:
    def __init__(self, item = None, link = None):
        """Initializes a LinkedList object"""
        self.item = item
        self.link = link
        self._head = None
        self._tail = None
        self._len = 0

        if item is not None:
            for x in item:
                self.add_last(x)

    def __len__(self):
        """Returns length of linked list"""
        return self._len
    
    def get_head(self):
        """Returns item stored in self._head, or None for an empty LinkedList"""
        if self._head is not None:
            return self._head.item
        else:
            return None
    
    def get_tail(self):
        """Returns item stored in self._tail, or None for an empty LinkedList"""
        if self._tail is not None:
            return self._tail.item
        else:
            return None
    
    def add_first(self, item):
        """Adds a node to the fron of the LinkedList with item"""
        #create new node, update head, update length, (if first node, tail == node)
        if self._head is None and self._tail is None:
            new_node = Node(item)
            self._head = new_node
            self._tail = new_node
        else:
            new_node = Node(item, self._head)
            self._head = new_node
            self._tail = self._tail
        self._len += 1

    def add_last(self, item):
        """Adds a node to the end of the LinkedList with item"""
        if self._head is None and self._tail is None:
            self.add_first(item)
        else:
            #link becomes the new node, the tail is the link
            new_node = Node(item)
            self._tail.link = new_node
            self._tail = new_node
            self._len += 1

    def remove_first(self):
        """Removes first node from LinkedList and returns its item"""
        if self._head is None and self._tail is None:
            raise RuntimeError("Empty Doubly Linked List")
        else:
            remove = self._head.item

            #the next link becomes the new head
            self._head = self._head.link
            if self._head is None:
                self._tail = None
            self._len -= 1
            return remove

    def remove_last(self):
        """Removes last node from LinkedList and returns its item"""
        if self._head is None and self._tail is None:
            raise RuntimeError("Empty Doubly Linked List")
        elif self._head == self._tail:
            return self.remove_first()
        else:
            remove = self._tail.item

            currentNode = self._head
            #traverses the linked list until the second to last node
            while currentNode.link != self._tail:
                currentNode = currentNode.link

            #sets the current node as the tail
            self._tail = currentNode
            self._tail.link = None
            self._len -= 1
            return remove
    
