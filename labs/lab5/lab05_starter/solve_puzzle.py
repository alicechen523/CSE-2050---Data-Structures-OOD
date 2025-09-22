def solve_puzzle(board): # Make sure to add input parameters here
    """Returns True(False) if a given board is (is not) solveable"""
    # 1) Base case: have you found a valid solution?
    # 2) Find all valid next-steps
    # 3) Recursively explore next-steps, returning True if any valid solution is found

    cache = set()  #set that stores which indexes of the board we have been to already

    def helper(current):
        """Memoization helper function"""

        #last position on board
        if current == len(board) - 1:
            return True
    
        #if we keep landing on the same spot without ever reaching the end
        #checks if current has been visited before
        if current in cache:
            return False
    
        #iterating through board 
        cache.add(current)

        CW_position = (current + board[current]) % len(board)
        CCW_position = (current - board[current]) % len(board)

        return helper(CW_position) or helper(CCW_position) 
    
    return helper(0)
