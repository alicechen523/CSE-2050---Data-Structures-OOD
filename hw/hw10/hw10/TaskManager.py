class Entry:
    """Represents an entry in the priority queue."""
    def __init__(self, priority, process_id):
        """Initializes an Entry object with a given priority and process ID."""
        self.priority = priority
        self.process_id = process_id

    def __repr__(self):
        """Returns a string representation of the Entry object."""
        return f"Entry(priority={self.priority}, process_id={self.process_id})"

    ####### Implement all Entry class methods under this line #######
    def __gt__(self, other):
        """Compares the priority of this entry with another entry.
        Returns:bool: True if this entry has higher priority than the other, False otherwise."""
        return self.priority > other.priority
        
    def __eq__(self, other):
        """Checks if this entry is equal to another entry based on priority.
        Returns:bool: True if the priorities are equal, False otherwise."""
        return self.priority == other.priority
        
class MaxHeap:
    """Represents a max heap data structure."""
    def __init__(self):
        """Initializes a MaxHeap object."""
        self._heap = []

    def _parent(self, i):
        """"Returns the parent index for a given tree node index"""
        return (i-1)//2
    
    def _left(self, i):
        """Returns the index of the root of the left child subtree for a given tree node index"""
        return 2*i+1
    
    def _right(self, i):
        """Returns the index of the root of the right child subtree for a given tree node index"""
        return 2*i+2
    
    def _children(self, i):
        """Returns a list containing only the left and right child subtree root indices for a given index"""        
        left = self._left(i)
        right = self._right(i)

        children = []
        #checks if left and right are within the indices of the heap
        #appends children to list if they are within the bounds
        if left < len(self._heap):
            children.append(left)
        if right < len(self._heap):
            children.append(right)
        return children

    ####### Implement all MaxHeap class methods under this line #######
    def put(self, entry):
        """Inserts an entry into the max heap."""
        self._heap.append(entry)
        self._upheap(len(self._heap) - 1)
        
    def remove_max(self):
        """Removes and returns the entry with the maximum priority from the max heap.
        Returns:The process ID that was removed from the queue. raise IndexError if the heap is empty"""
        if len(self._heap) == 0:
            raise IndexError("Heap is empty")
        
        L = self._heap
        max_item = L[0] #item to be removed

        L[0] = L[-1] #takes last element and updates root value
        L.pop() #removes the empty last index

        self._downheap(0)
        return max_item.process_id

    def change_priority(self, process_id, new_priority):
        """Changes the priority of a process in the max heap.
        Returns:bool: True if the priority change was successful, False otherwise."""
        for entry in self._heap:
            if entry.process_id == process_id: #looks for entry with matching process id
                old_priority = entry.priority
                entry.priority = new_priority #updating priority
                index = self._heap.index(entry) #index of the changed entry

                #comparing if new priority is larger than the old priority
                if new_priority > old_priority:
                    self._upheap(index)
                elif new_priority < old_priority:
                    self._downheap(index)
                return True
        return False


    def _upheap(self, index):
        """Performs up-heap operation to maintain heap property after insertion."""
        L = self._heap
        parent = self._parent(index)

        #if the new element is bigger than root but smaller than parent
        #swap new element and parent
        if index > 0 and L[index] > L[parent]:
            self._swap(index, parent)
            self._upheap(parent)

    def _swap(self, i, j):
        """Swaps elements"""
        L = self._heap
        L[i], L[j] = L[j], L[i]


    def _downheap(self, index):
        """Performs down-heap operation to maintain heap property after removal."""
        L = self._heap
        children = self._children(index)

        #if current index has children
        if children:
            max_child = max(children, key = lambda x: L[x])

            #if current index is smaller than max child, swap them
            if L[index] < L[max_child]:
                self._swap(index, max_child)
                self._downheap(max_child)

    def __len__(self):
        """len is number of items in PQ"""    
        return len(self._heap)      


class TaskManager:
    """Manages the execution of processes using a priority queue."""
    def __init__(self):
        """Initializes a TaskManager object."""
        self.processor_queue = MaxHeap()
    
    ####### Implement all TaskManager class methods under this line #######
    def add_process(self, entry):
        """Adds a process to the processor queue."""
        #adds entry to PQ
        self.processor_queue.put(entry)

    def remove_process(self):
        """Removes and returns the process with the highest priority from the processor queue."""
        return self.processor_queue.remove_max()
