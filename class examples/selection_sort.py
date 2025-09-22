def selection_sort(L):
    n = len(L)
    num_swaps = 0
    for i in range(n):
        min_index = i
        for j in range(i, n): #things we haven't sorted yet
            if L[j] < L[min_index]:
                min_index = j
        L[i], L[min_index] = L[min_index], L[i]
        num_swaps += 1
    return num_swaps



def insertion_sort(L):
    n = len(L)
    for i in range(n):
        for j in range(i, 0, -1):
            if L[j - 1] > L[j]:
                L[j - 1], L[j] = L[j], L[j - 1]

def insertion_sort_adaptive(L):
    n = len(L)
    for i in range(n):
        j = i
        while j > 0 and L[j-1] > L[j]:
            L[j-1], L[j] = L[j], L[j-1]
            j -= 1


if __name__ == "__main__":
    L = list(reversed(range(10)))
    print(f"Before Sorting: {L}")
    print(selection_sort(L))
    print(f"After Sorting: {L}")