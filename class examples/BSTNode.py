class BSTNode:
    def __init__(self, key, value):
        """Initializing a tree node"""
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self._len = 1

    def get(self, key):
        """Searching for a key within the tree"""
        if key == self.key:
            return self.value
        if key < self.key:
            if self.left is not None:
                #only looks through left subtree
                return self.left.get(key) 
        elif self.right is not None:
            #only looks through right subtree
            return self.right.get(key)
        raise KeyError(f"{key} not found in tree")
    
    def put(self, key, value):
        """Inserting a new key into a BST"""
        # use binary search to find an appropriate empty spot for new key
        # once the right spot is found, create a new BSTNode and assign it to the subtree of the parent node
        if key == self.key:
            self.value = value #updating value if key already exists

        elif key < self.key:
            if self.left is None:
                self.left = BSTNode(key, value)
            else:
                self.left.put(key, value)
        
        else:
            if self.right is None:
                self.right = BSTNode(key, value)
            else:
                self.right.put(key, value)
        self._updatelength()

    def _updatelength(self):
        len_left = len(self.left) if self.left is not None else 0
        len_right = len(self.right) if self.right is not None else 0
        self._len = 1 + len_left + len_right #includes itself


    def floor(self, key):
        """Returns the node that has the largest key in the mapping that is <= k, else None"""
        #this node has the same key as input key -> must be floor
        if key == self.key:
            return self
        
        #if this node's key is greater than input key, it cannot be the floor
        #the floor must be in the left sub-tree (if it exists)
        #bigger number than key
        elif key < self.key:
            if self.left is not None: #checking left subtree
                return self.left.floor(key)
            else:
                return None #if left subtree is None, there is nothing to check
            
        #this node is potentially the floor, but there could be a node 
        #with a larger key in the right subtree that is <= input key
        #smaller number than key
        elif key > self.key:
            if self.right is not None:
                floor = self.right.floor(key)
            #     return floor if floor is not None else self
            # else:
            #     return self
                return self if floor is None else floor

    def ceil(self, key):
        """Returns the node that has the smallest key that is >= input key"""        
        if key == self.key:
            return self
        
        elif key > self.key:
            if self.right is not None:
                return self.right.ceil(key)
            else:
                return None
        
        elif key < self.key:
            ceil = None
            if self.left is not None:
                ceil = self.left.ceil(key)
            return self if ceil is None else ceil

    def remove(self, key):
        """Removes node with input key; returns the node that replaces its position"""
        if key == self.key:
            if self.left is None:
                return self.right
            if self.right is None: 
                return self.left
            #removing node with 2 children
            #swap current node with max node on left branch of current node
            self._swapwith(self.left.max_node())
            self.left = self.left.remove(key)
            
        #binary search until you reach input key
        elif key < self.key and self.left is not None:
            self.left = self.left.remove(key)
        elif key > self.key and self.right is not None:
            self.right = self.right.remove(key)
        else:
            raise KeyError
        
        self._updatelength
        return self
    
    def _swapwith(self, other):
        self.key, other.key = other.key, self.key
        self.value, other.value = other.value, self.value
    
    def max_node(self):
        return self.right.max_node() if self.right else self

    def height(node):
        return node.height if node else -1
    
    def _updateheight(self):
        self.height = 1 + max(self.height(self.left), self.height(self.right))
        
    def rotate_left(self):
        new_root = self.right
        self.right = new_root.left #attaching the floating node to current
        new_root.left = self
        self._updatelength()
        new_root._updateheight()
        return new_root
    
    def rotate_right(self):
        new_root = self.left
        self.left = new_root.right
        new_root.right = self
        self._updatelength()
        new_root._updatelength()
        return new_root

    def update(node):
        if node:
            node._updatelength()
            node._updateheight()

    def rebalance(self):
        bal = self.balance()
        #unbalanced
        if bal == -2:
            if self.left.balance() > 0:
                self.left = self.left.rotate_left()
            new_root = self.rotate_right()

        elif bal == 2:
            if self.right.balance() < 0:
                self.right = self.right.rotate_right()
            new_root = self.rotate_left()

        else:
            return self
        
        #updating stuff
        self.update(new_root.left)
        self.update(new_root.right)
        self.update(new_root)
        return new_root


