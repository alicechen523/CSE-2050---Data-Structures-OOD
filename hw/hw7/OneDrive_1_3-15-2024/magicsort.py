import math
from enum import Enum

INVERSION_BOUND = 10  # pre-defined constant; independent of list input sizes

class MagicCase(Enum):
    GENERAL = 0
    SORTED = 1
    CONSTANT_NUM_INVERSIONS = 2
    REVERSE_SORTED = 3


def linear_scan(L):
    """Returns sorted, reversed_sorted, constant_num_inversions, or general depending on the input list"""
    #if L is already sorted, return sorted
    for i in range(len(L) - 1):
        if L[i] > L[i + 1]:
            break
    else:
        #checks if we have reached the end of the list
        if i == (len(L) - 2):
            return MagicCase.SORTED
    
    #if L is reverse sorted, return reverse_sorted
    for i in range(1, len(L)):
        if L[i - 1] < L[i]:
            break
    else:
        #checks if we have reached the end of the list without breaking
        return MagicCase.REVERSE_SORTED
    
    #if L has fewer than inversion_bound adjacent elements inverted, return constant_num_inversions
    inversion_count = 0
    for i in range(1, len(L)):
        if L[i - 1] > L[i]:
            inversion_count += 1
    if inversion_count < INVERSION_BOUND:
        return MagicCase.CONSTANT_NUM_INVERSIONS

    #if none of the above apply, return general
    return MagicCase.GENERAL


def reverse_list(L, alg_set=None):
    """Reverses the input list"""
    left = 0
    right = len(L) - 1

    while left < right:
        #swap elements 
        L[left], L[right] = L[right], L[left]

        #updating left and right
        left += 1
        right -= 1


def magic_insertionsort(L, left, right, alg_set=None):
    """Uses insertion sort to sort the sublist given by L[left:right] in place"""
    for i in range(left + 1, right):
        j = i
        while j >= left + 1 and L[j-1] > L[j]:
            L[j-1], L[j] = L[j], L[j-1]
            j -= 1


def magic_mergesort(L, left, right, alg_set=None):
    """Uses mergesort to sort sublists with over 20 items"""
    if right - left <= 20:
        #reporting itself as used
        if alg_set is not None: 
            alg_set.add("magic_insertionsort")
        return magic_insertionsort(L, left, right, alg_set)

    middle = (left + right) // 2
    #sorting both halves
    magic_mergesort(L, left, middle, alg_set)
    magic_mergesort(L, middle, right, alg_set)
    #merging the sorted halves together
    merge(L, left, middle, right)

def merge(L, left, middle, right):
    """Merges the sorted halves together"""
    i = 0 #index for left side
    j = 0 #index for right side
    left = L[left:middle]
    right = L[middle:right]

    while i < len(left) or j < len(right): #go until we reach the end of left or right
        #case 1: take from left
        #happens when right is empty or left has the next smallest element
        if j == len(right) or (i < len(left) and left[i] < right[j]):
            L[i+j] = left[i]
            i += 1
        
        #case 2: take from right
        else:
            L[i+j] = right[j]
            j += 1

def magic_quicksort(L, left, right, depth=0, alg_set=None):
    """Uses quicksort to sort the sublist given by left and right indexes"""
    #checking for insertion sort
    if right - left <= 20:
        #reporting itself as used
        if alg_set is not None: 
            alg_set.add("magic_insertionsort")
        return magic_insertionsort(L, left, right, alg_set)
    
    #checking for max depth
    #n = right - left + 1
    max_depth = math.log2(right - left + 1) + 1
    if depth > 2 * max_depth:
        #reporting itself as used
        if alg_set is not None: 
            alg_set.add("magic_mergesort")
        return magic_mergesort(L, left, right, alg_set)
    
    pivot = partition(L, left, right)

    #sorting the two partitions with updated pivots
    magic_quicksort(L, left, pivot, depth + 1, alg_set)
    magic_quicksort(L, pivot + 1, right, depth + 1, alg_set)
    
    #reporting itself as used
    if alg_set is not None: 
        alg_set.add("magic_quicksort")

def partition(L, left, right):
    """Helper function for quicksort"""
    #pivot is the last element in sublist
    pivot = right - 1
    i = left
    j = pivot - 1 #second to last element

    while i < j:
        #move i to an element that is bigger than pivot element
        while L[i] < L[pivot]:
            i += 1
        #move j to an element that is smaller than pivot element
        while L[j] >= L[pivot] and i < j:
            j -= 1
        #swap elements 
        if i < j:
            L[i], L[j] = L[j], L[i]
    
    #swap pivot if L[i] > L[pivot]
    if L[i] >= L[pivot]:
        L[pivot], L[i] = L[i], L[pivot]
        pivot = i

    #returning index of pivot
    return pivot
        

def magicsort(L, alg_set = None):
    """Hybrid sorting algorithm"""
    input = linear_scan(L)

    #set to keep track of all of the algorithms called
    alg_set = set()

    if input == MagicCase.SORTED:
        return L
    
    elif input == MagicCase.REVERSE_SORTED:
        alg_set.add("reverse_list")
        reverse_list(L, alg_set)
        return alg_set
        
    elif input == MagicCase.CONSTANT_NUM_INVERSIONS:
        magic_insertionsort(L, 0, len(L), alg_set)
        alg_set.add("magic_insertionsort")
        return alg_set
    
    #general case
    else:
        #adds insertion, merge, or quicksort to set depending on conditions 
        magic_quicksort(L, 0, len(L), 0, alg_set)
        return alg_set
        
