###############################################################################
# Collaboration                                                               #
# -------------                                                               #
# You can collaborate with up to 3 classmates (for a total of 4 students per  #
# group). If you do so, remember not to share code directly. Discussions are  #
# fine, code sharing is not. Also note that all have to submit individually.  #
#                                                                             #
# Enter any collaborators here:                                               #
# Collaborator 1:                                                             #
# Collaborator 2:                                                             #
# Collaborator 3:                                                             #
###############################################################################

def fizzbuzz(start, finish):
    """Prints numbers from start to finish. Multiples of 3 are replaced with 
    "fizz" and multiples of 5 are replaced with "buzz". Multiples of both 3 
    and 5 are replaced with "fizzbuzz". Numbers that are not multiples but 
    contain 3 or 5 are replaced with "fizz", "buzz", or "fizzbuzz". """
    
    for num in range(start, finish + 1, 1):
        # Prints "fizzbuzz" iF num is a multiple of both 3 and 5
        if (num % 3 == 0) and (num % 5 == 0):
            print("fizzbuzz")

        # Prints fizbuzz if num is a multiple of 3 and contains 5
        elif (num % 3 == 0) and ("5" in str(num)):
            print("fizzbuzz")

        # Prints fizbuzz if num is a multiple of 5 and contains 3
        elif (num % 5 == 0) and ("3" in str(num)):
            print("fizzbuzz")

        # Prints "fizz" is num is a multiple of 3 only
        elif num % 3 == 0:
            print("fizz")

        # Prints "buzz" is num is a multiple of 5 only
        elif num % 5 == 0:
            print("buzz")

        # If num is not a multiple, then it checks if num contains 3 or 5
        else:
            # Prints "fizzbuzz" if num contains 3 and 5
            if ("3" in str(num)) & ("5" in str(num)):
                print("fizzbuzz")            

            # Prints "fizz" if num contains 3 
            elif ("3" in str(num)):
                print("fizz")

            # Prints "buzz" if num contains 3
            elif ("5" in str(num)):
                print("buzz")
                
            # Prints num if the above is not true
            else:
                print(num)


