
def any_two_sum(numbers, total):
    """Returns True if any 2 integers in numbers sum to total"""
    past_nums = set() #stores the nums that have been iterated before

    for num in numbers: 
        #Finds out what the other number is needed to make total
        pair = total - num
        #True if the number needed to add to num to equal total is in the set
        if pair in past_nums: 
            return True
        #Adds to set so that if True, the other pair will be in the set
        past_nums.add(num)
    return False