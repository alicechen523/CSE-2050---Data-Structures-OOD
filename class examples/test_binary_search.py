import unittest
from binary_search import binary_search_slice, binary_search

class Test_Binary_Search(unittest.TestCase):
    def test_empty_list(self):
        """Tests binary search method with empty list"""
        L = []
        self.assertFalse(binary_search(L, 42))

    def test_false(self):
        """Tests if item not in list"""
        L = [1, 2, 3, 4]
        for item in range(5,10):
            self.assertFalse(binary_search(L, item))
    
    def test_false(self):
        """Tests if item not in list"""
        L = [1, 2, 3, 4]
        for item in L:
            self.assertTrue(binary_search(L, item))
        
    def test_large(self):
        L = list(range(100))
        for item in L:
            self.assertTrue(binary_search(L, item))
        for item in range(101,200):
            self.assertFalse(binary_search(L, item))

unittest.main()