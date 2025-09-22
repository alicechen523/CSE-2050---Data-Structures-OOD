def merge_sort(L):
    #Base Case
    if len(L) < 2:
        return 
    
    #divide
    mid = len(L) // 2
    A = L[:mid]
    B = L[mid:]

    merge_sort(A)
    merge_sort(B)

    merge(A, B, L)


def merge(A, B, L):
    i = 0 #index for A
    j = 0 #index for B
    #L already has length of len(A) + len(B), space allocated for the nums

    while i < len(A) or j < len(B): #go until we reach the end of A or B
        #case 1: take from A
        #happens when B is empty or A has the next smallest element
        if j == len(B) or (i < len(A) and A[i] < B[j]):
            L[i + j] = A[i]
            i += 1

        #case 2: take from B
        else:
            L[i + j] = B[j]
            j += 1