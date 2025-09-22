class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.data})"

############################################
### Please do not alter the above class. ###
############################################

def height(t):
    """Returns the height of the tree t; returns -1 for empty tree"""
    if t is None:
        return -1
    #returns the max height from the left or right 
    return 1 + max(height(t.left), height(t.right))

def size(t):
    """Returns the number of nodes in the tree t"""
    if t is None:
        return 0
    #traverses through left and right subtree and adds one every time
    return 1 + size(t.left) + size(t.right)

def find_min(t):
    """Returns the min element contained within a node in the tree t"""
    """Returns float("inf") for empty tree"""
    if t is None:
        return float("inf")
    #returns the max of current node, left, or right
    return min(t.data, find_min(t.left), find_min(t.right))

def find_max(t):
    """Returns the max element"""
    if t is None:
        return float("-inf")

    #returns the min of current node, left, or right
    return max(t.data, find_max(t.left), find_max(t.right))

def contains(t, k):
    """Returns True if and only if k is in tree t"""
    if t is None:
        return False
    elif t.data == k:
        return True
    else:
        #checks left and right for k
        return contains(t.left, k) or contains(t.right, k)
    
def in_order(t):
    """Returns a list containing contents of each node in in-order traversal"""
    if t is None:
        return []
    #left, top, right
    return in_order(t.left) + [t.data] + in_order(t.right)

def pre_order(t):
    """Returns a list containing contents of each node in pre-order traversal"""
    if t is None:
        return []
    #top, left, right
    return [t.data] + pre_order(t.left) + pre_order(t.right)

def post_order(t):
    """Returns a list containing contents of each node in post-order traversal"""
    if t is None:
        return []
    #left, right, top
    return post_order(t.left) + post_order(t.right) + [t.data]
