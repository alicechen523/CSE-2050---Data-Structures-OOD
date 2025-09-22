import random
import time
def bubble_sort(arr, n=None, num_swaps=0):
    """
    Sorts an array using the recursive Bubble Sort algorithm.

    Parameters:
        arr (list): The unsorted list to be sorted.
        n (int, optional): The length of the unsorted portion of the array. 
            Defaults to None, which implies the entire array length.
        num_swaps (int): The number of swaps made during the sorting process.

    Returns:
        tuple: A tuple containing the sorted array and the number of swaps.

    """
    if n is None: #whole list not sorted
        n = len(arr)

    if n <= 1: #the lsat number in arr should be sorted already
        return arr, num_swaps

    #iterating through arr
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            arr[i], arr[i + 1] = arr[i + 1], arr[i]
            num_swaps += 1

    return bubble_sort(arr, n - 1, num_swaps)

    #recursively calling with updated arr
    return bubble_sort(arr, n - 1, num_swaps)


def selection_sort(arr, end=None, num_swaps=0):
    """
    Sorts an array using the recursive Selection Sort algorithm based on the largest element each time.

    Parameters:
        arr (list): The unsorted list to be sorted.
        end (int): The index up to which the sorting process is done.
        num_swaps (int): The number of swaps made during the sorting process.

    Returns:
        tuple: A tuple containing the sorted array and the number of swaps.

    """
    #Selection Sort: finds min and swaps value with current index
    if end is None:
        end = len(arr) - 1

    if end <= 0: #no sorting needs to be done
        return arr, num_swaps
    
    max_index = arr.index(max(arr[:end + 1])) #finds the index of max element 
    arr[end], arr[max_index] = arr[max_index], arr[end] #swaps max element with last element
    num_swaps += 1

    return selection_sort(arr, end - 1, num_swaps + 1)

def insertion_sort(arr, n=None, num_swaps=0):
    """
    Sorts an array using the recursive Insertion Sort algorithm.

    Parameters:
        arr (list): The unsorted list to be sorted.
        n (int, optional): The length of the unsorted portion of the array. 
            Defaults to None, which implies the entire array length.
        num_swaps (int): The number of swaps made during the sorting process.

    Returns:
        tuple: A tuple containing the sorted array and the number of swaps.

    """
    #Insertion Sort: checks current value with next value. If bigger they swap, then checks the rest of the list before 
    if n is None:
        n = len(arr)
    
    if n <= 1:
        return arr, num_swaps

    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0 and (arr[j] > key): #moves elements bigger than key to the next index
            arr[j - 1] = arr[j]
            j -= 1
            num_swaps += 1
        arr[j + 1] = key #moves key to the right position
        
    return insertion_sort(arr, n - 1, num_swaps)

if __name__ == "__main__":

    L = [3, 4, 2, 7, 9, 1]
    L2 = [1, 2, 3, 4, 5, 6, 7]
    print(bubble_sort(L))
    print(selection_sort(L))
    print(insertion_sort(L))
