def find_factors(L):
    """Returns a dictionary of item:[factors] for every item in L"""
    d = dict()

    for item in L:
        #create an empty dict
        d[item] = []
        for item2 in L:
            if item % item2 == 0:
                d[item].append(item2)

    return d

if __name__ == "__main__":
    print(find_factors([6, 7, 18, 1, 3]))