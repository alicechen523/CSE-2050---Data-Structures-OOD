import unittest
from find_factors import find_factors

class Test_Find_Factors(unittest.TestCase):
    def test_factors(self):
        """Tests if the test_factors method returns the expected result"""
        expected = {6: [6, 1, 3], 7: [7, 1], 18: [6, 18, 1, 3], 1: [1], 3: [1, 3]}
        L = [6, 7, 18, 1, 3]
        actual = find_factors(L)

        self.assertEqual(actual, expected)

    def test_empty(self):
        """Tests with an empty list"""
        L = []
        self.assertEqual(find_factors(L), dict())

    def test_duplicates(self):
        """Tests for duplicates"""
        L = [1, 1, 1, 1, 1]
        expected = {1: [1, 1, 1, 1, 1]}
        self.assertEqual(find_factors(L), expected)

unittest.main()
