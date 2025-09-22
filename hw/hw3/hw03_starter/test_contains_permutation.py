import unittest
from contains_permutation import contains_permutation

class Test_Contains_Permutation(unittest.TestCase):
    def test_contains_permutation(self):
        """Returns True if input contains a substring that is a permutaiton of pattern"""

        #TEST 1
        input1 = "abcdef"
        pattern1 = "cab"
        self.assertTrue(contains_permutation(input1, pattern1))

        #TEST 2
        input2 = "keyboard"
        pattern2 = "boy"
        self.assertTrue(contains_permutation(input2, pattern2))

        #TEST 3
        input3 = "patriots"
        pattern3 = "sit"
        self.assertFalse(contains_permutation(input3, pattern3))

unittest.main()