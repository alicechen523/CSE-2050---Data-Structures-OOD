min_index = 0
    for j in range(end + 1): #things we haven't sorted
        if arr[j] < arr[min_index]: #finding the index of min element 
            min_index = j

    arr[0], arr[min_index] = arr[min_index], arr[0] #swapping min element with current element 
    if min_index != 0:
        num_swaps += 1