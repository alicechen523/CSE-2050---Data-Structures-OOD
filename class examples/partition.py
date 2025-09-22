from random import randrange

def _partition(L, left, right):
    """Partitions L for quicksort and returns index of pivot"""
    pivot = randrange(left, right)
    L[pivot], L[right - 1] = L[right - 1], L[pivot]
    
    pivot = right - 1
    i = left
    j = pivot - 1

    while i < j:
        #moves i to index of element where it is larger than pivot element
        while L[i] < L[pivot]:
            i += 1
        #moves j to index of element where it is smaller than pivot element
        while i < j and L[j] >= L[pivot]:
            j -= 1
        #swapping elements if i < j
        if i < j:
            L[i], L[j] = L[j], L[i]
    
    #swapping pivot if L[i] > L[pivot]
    if L[pivot] <= L[i]:
        L[pivot], L[i] = L[i], L[pivot]
        pivot = i
    
    #return index of pivot
    return pivot

def quicksort(L):
    """Sorts L in-place"""
    _quicksort(L, 0, len(L))

def _quicksort(L, left, right):
    """Helper function for quicksort"""
    #base case
    if right - left < 2:
        return
    
    #divide
    pivot = _partition(L, left, right)

    #conquer
    _quicksort(L, left, pivot)
    _quicksort(L, pivot + 1, right)

    #combine
    #there is nothing to combine

