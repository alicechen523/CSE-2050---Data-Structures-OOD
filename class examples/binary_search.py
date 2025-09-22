def binary_search_slice(L, item):
    """Returns True if and only if item is in the sorted list L"""
    # Base Case: empty list, return False
    if len(L) == 0:
        return False
    
    # if item is larger than last element in list
    if item > L[-1]:
        return False
    
    # Determine middle index
    middle = len(L) // 2

    # Terminating CaseL see if middle item is item 
    if L[middle] == item:
        return True
    
    # if item is to the left of the middle element
    if item < L[middle]:
        return binary_search_slice(L[:middle], item)
    else:
        # if item is to the right of the middle element
        return binary_search_slice(L[middle + 1:], item)
    
def binary_search(L, item):
    return _binary_search(L, item, 0, len(L))

def _binary_search(L, item, left = 0, right = None):
    """Returns True if and only if item is in the sorted list L"""
    # Base Case: empty list
    if left == right:
        return False
    
    # get middle element
    middle = (right + left) // 2

    # Terminating Case: middle item is item
    if item == L[middle]:
        return True
    
    elif item < L[middle]:
        return _binary_search(L, item, left, middle) # right = middle

    else: #item > L[middle]
        return _binary_search(L, item, middle + 1, right) #left = middle + 1
