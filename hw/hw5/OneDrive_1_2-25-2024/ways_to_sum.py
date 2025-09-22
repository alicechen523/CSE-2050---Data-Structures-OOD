
def ways_to_sum_memo(n, total):
    """Uses memoization to determine how many different ways to sum die rolls to a given total"""
    # Stores past calculations in dictionary    
    cache = {}

    def helper(n, total):
        """Helper method"""
        # Base Case: If total is negative or the die has negative or 0 sides, return 0
        # If total is 0, return 1
        if total < 0 or n <= 0:
            return 0
        elif total == 0 or total == 1:
            return 1
    
        # Checks to see if current calculation is in cache
        if (n, total) in cache:
            return cache[(n, total)]
        
        # Recursive way
        ways = 0
        for possible_roll in range(1, n + 1):
            remaining_total = total - possible_roll
            ways += helper(n, remaining_total)
        
        # total is the remaining total
        cache[(n, total)] = ways
        
        return ways
    return helper(n, total)


def ways_to_sum_tab(n, total):
    """Uses tabulation to determine how many different ways to sum die rolls to a given total"""
    # initializes a list cache with length (total + 1) of 0's
    cache = [0 for i in range(0, total + 1)]
    # if the total is 0, there is 1 way 
    cache[0] = 1

    # Fill up the table iteratively
    for i in range(1, total + 1):
        for j in range(1, n + 1):
            if i - j >= 0:
                # Add the number of ways to reach i-j to the current total
                cache[i] += cache[i - j]

    # returns the final value of ways for total
    return cache[total]
