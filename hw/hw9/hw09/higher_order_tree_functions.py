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

def count_failures(pred, t):
    """Takes pred function (a function that returns True or False)"""
    """Returns the number of nodes in the tree t whose data fails the pred"""
    if t is None: #empty tree
        return 0
    else:
        count = 0
        if pred(t.data) is False:
            count += 1

        #recusrively goes through left and right and counts the failures
        count += count_failures(pred, t.left)
        count += count_failures(pred, t.right)

        return count

def tree_map(f, t):
    """Takes a function f, 
    returns a new tree consisting of the nodes from t such that f has been
    applied to the data within each of the nodes in t"""
    """Does not mutate the tree t"""
    if t is None:
        return None
    else:
        #apply current node from t to the function f
        #make a new TreeNode
        applied_node = TreeNode(f(t.data))

        #traverses through left and right subtrees and applies them to the function f
        applied_node.left = tree_map(f, t.left)
        applied_node.right = tree_map(f, t.right)

        #returns a new tree; original t is not changed
        return applied_node


def tree_apply(f, t):
    """Takes a function f and applies it to the data of each node of tree t"""
    """Mutates the tree t"""
    if t is None:
        return t
    else:
        #apply current node from t to the function f 
        t.data = f(t.data)

        #traverses through left and right subtrees and apply the function f
        tree_apply(f, t.left)
        tree_apply(f, t.right)
