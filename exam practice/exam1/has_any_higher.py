def has_any_higher_fast(L1, L2):
    max = max(L2)

    for item in L1:
        if item > max:
            return True
    
    return False

