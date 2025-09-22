from linkedlist import Node, LinkedList # get linkedlist.py from lab
 
class ReversableLinkedList(LinkedList):
    def reverse(self):
        """Reverses the direction of the linked list by redirecting all link attributes"""
        current_node = self._head
        prev = None

        #loops until the end of linked list
        while current_node is not None:
            next_node = current_node.link
            #reverses the link from right to left
            current_node.link = prev
            prev = current_node
            #updates to the next node in linked list
            current_node = next_node

        #swaps head and tail after reversing 
        self._head, self._tail = self._tail, self._head


class SortedLinkedList(LinkedList):
    def add_sorted(self, item):
        """Inserts the new node in the linked list in order"""
        add_node = Node(item)
        current_node = self._head

        #if linked list is empty, it becomes head and tail
        if self._head is None and self._tail is None:
            self._head = add_node
            self._tail = add_node
        
        #if add_node is smaller than the head, it becomes the head
        elif item <= self._head.item:
            add_node.link = self._head
            self._head = add_node
            
        #if add_node is bigger than the tail, it becomes the tail
        elif item >= self._tail.item:
            self._tail.link = add_node
            self._tail = add_node

        else:
            #iterates through the list to see what position to insert into, assuming the linked list is already sorted
            while current_node.link.item < item:
                current_node = current_node.link

            add_node.link = current_node.link
            current_node.link = add_node
        self._len += 1

    def add_first(self, item):
        """Raises error if attempting to use add_first method"""
        raise NotImplementedError(f"Use add_sorted({item}) instead")
    
    def add_last(self, item):
        """Raises error if attempting to use add_last method"""
        raise NotImplementedError(f"Use add_sorted({item}) instead")
    
class UniqueLinkedList(LinkedList):
    def remove_dups(self):
        """Removes any nodes with duplicate items from linked list, keeping the earliest node with the item"""
        """Returns a dictionary of item:count representing how many copies of each item were removed"""
        """including a count of 0 for any items that only occured once"""
        count = {}

        current_node = self._head
        prev_node = None

        while current_node is not None:
            item = current_node.item
            #checks if the item is in the dict
            if item in count:
                count[item] += 1
                
                #removing duplicate at the end of the linked list
                if current_node == self._tail:
                    self._tail = prev_node
                    self._tail.link = None
                else:
                    #removing dups
                    prev_node.link = current_node.link #removes current_node
                    
                self._len -= 1
            else:
                count[item] = 0
                
            #updates variables
            prev_node = current_node
            current_node = current_node.link

        return count
    

    def reverse_list(L):
        # base case
        if len(L) == 0:
            return []
        
        # recursive case
        last = L[-1]
        reverse_list = reverse_list(L[:-1])

        #combine 
        return [last] + reverse_list
