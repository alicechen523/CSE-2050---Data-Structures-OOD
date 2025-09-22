class ListPQ: 
    #unsorted array
    def __init__(self):
        self._L = []

    def insert(self, n):
        self._L.append(n) #O(1)

    def peekMin(self):
        return min(self._L) #O(n)
    
    def removeMin(self):
        minNUm = min(self._L) #O(n)
        self._L.remove(minNUm) #O(n) - shifting elements around
        return minNUm
    

class SortedListPQ:
    def __init__(self):
        self._L = []

    def insert(self, n):
        self._L.append(n)
        self._L.sort(reverse=True) #O(n) to sort
        
    def peekmin(self):
        return self._L[-1] #returns last element in list
        #O(1)

    def removemin(self):
        minNum = self._L[-1]
        self._L.pop() #O(1)
        return minNum
    

#if we use a self-balancing BST, it would take O(logn) for all methods
#we don't need to implement everything in BST
#...and there is another thing that is more efficient that 
#...heaps

class Entry:
    def __init__(self, item, priority):
        self.priority = priority
        self.item = item

    def __lt__(self, other):
        return self.priority < other.priority

class HeapPQ:
    def __init__(self):
        self._entries = []

    def __len__(self):
        return len(self._entries)
    
    def _parent(self, i):
        """Returns the parent index for a given tree node index"""
        return (i-1)//2
    
    def _left(self, i):
        """Returns the index of the root of the left child subtree for a given tree node index"""
        return 2*i+1
    
    def _right(self, i):
        """Returns the index of the root of the right child subtree for a given tree node index"""
        return 2*i+2
    
    def _children(self, i):
        """Returns an iterable containing only the left and right child subtree root indices for a given index"""
        left = self._left(i)
        right = self._right(i)
        return range(left, min(len(self)), right + 1)
    
###############################################################################################################################################
    def peekmin(self):
        return self._entries[0] #always the root of tree
    #O(1) running time

###############################################################################################################################################
    def insert(self, item, priority): #O(logn)
        #append an entry at end of list
        self._entries.append(Entry(item, priority))
        
        #making sure new element goes before parent if smaller
        self._upheap(len(self) - 1)

    def _upheap(self, i):
        """Kind of like insertion sort because everything above the inserted node is already sorted"""
        L = self._entries
        parent = self._parent(i)
        #if the new element isn't the root and smaller than parent
        #swap new element and parent
        if i > 0 and L[i] < L[parent]:
            self._swap(i, parent)
            self._upheap(parent)

    def _swap(self, i, j):
        L = self._entries
        L[i], L[j] = L[j], L[i]

###############################################################################################################################################
    def removemin(self):
        #remove root of the tree
        L = self._entries
        item = L[0]

        #replace the root with something
        #regain completeness and ordering
        #taking min of the children of the root and shifting everything up regains ordering but not always completeness

        #first: take last element and replace root for it
        #this regains completeness
        L[0] = L[-1]
        L.pop() #gets rid of empty index at the end of list 

        #now we need to regain heap-order
        self._downheap(0)
        return item
    
    def _downheap(self, i):
        L = self._entries
        children = self._children(i)

        #if i has children
        if children:
            min_child = min(children, key = lambda x: L[x])
            #lambda line: returns the index within children that corresponds to the smallest entry in L

            #if root is larger than min child, swap them
            if L[i] > L[min_child]:
                self._swap(i, min_child)
                self._downheap(min_child)

    
