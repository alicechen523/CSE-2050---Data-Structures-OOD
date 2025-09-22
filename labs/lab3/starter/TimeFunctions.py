import time

def time_function(func, args, n_trials = 10):
    """Returns the number of seconds to run func with args"""
    start_t = time.time()
    list = []
    for i in range(n_trials):
        func(args)
        time_taken = time.time() - start_t
        list.append(time_taken)
    return min(list)
    
def time_function_flexible(func, args, n_trials = 10):
    """The same as time_function but can take multiple args in the form of a tuple"""
    start_t = time.time()
    list = []
    for i in range(n_trials):
        func(*args)
        time_taken = time.time() - start_t
        list.append(time_taken)
    return min(list)

if __name__ == '__main__':
    # Some tests to see if time_function works
    def test_func(L):
        for item in L:
            item *= 2

    L1 = [i for i in range(10**5)]
    t1 = time_function(test_func, L1)

    L2 = [i for i in range(10**6)] # should be 10x slower to operate on every item
    t2 = time_function(test_func, L2)

    print("t(L1) = {:.3g} ms".format(t1*1000))
    print("t(L2) = {:.3g} ms".format(t2*1000))