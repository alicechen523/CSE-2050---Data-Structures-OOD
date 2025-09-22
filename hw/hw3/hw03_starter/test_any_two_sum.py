import unittest
from any_two_sum import any_two_sum

class Test_Any_Two_Sum(unittest.TestCase):
    def test_sum(self):
        """Returns True if any 2 integers in numbers sum to total"""
        #TEST 1
        numbers1 = [1,3,4,5]
        total1 = 7
        self.assertEqual(any_two_sum(numbers1, total1), True)

        #TEST 2
        numbers2 = [1,3,3,5]
        total2 = 6
        self.assertEqual(any_two_sum(numbers2, total2), True)

        #TEST 3
        numbers3 = [1,3,4,5]
        total3 = 10
        self.assertEqual(any_two_sum(numbers3, total3), False)

unittest.main()