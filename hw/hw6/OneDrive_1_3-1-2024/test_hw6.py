import unittest
from hw6 import bubble_sort, selection_sort, insertion_sort

class SortingTestFactory:
    """This class provides methods to generate test cases for sorting algorithms."""
    def setUp(self, sorting_alg):
        """
        Set up the sorting algorithm for testing.
        Args:
            sorting_alg (function): The sorting algorithm to be tested.
        """
        self.sorting_alg = sorting_alg

    #####################################################################################
    ################## implement the common test scenarios  #############################
    ############## empty list, sorted list, reverse sorted list, random list ############
    #####################################################################################
    
    def is_sorted(self, arr):
        """Returns True if a list is sorted, otherwise False"""
        return all(arr[i] <= arr[i + 1] for i in range(len(arr) - 1))
    
    def test_empty(self):
        """Tests an empty list"""
        arr = []
        sorted_arr, num_swaps = self.sorting_alg([])
        self.assertEqual(sorted_arr, [])
        self.assertTrue(self.is_sorted(sorted_arr))

    def test_sorted(self):
        """Tests sorting algorithms on an already sorted list"""
        arr = [1, 2, 3, 4, 5]  
        sorted_arr, num_swaps = self.sorting_alg([1, 2, 3, 4, 5])
        self.assertEqual(sorted_arr, [1, 2, 3, 4, 5])
        self.assertTrue(self.is_sorted(sorted_arr))      
    
    def test_reverse_sorted(self):
        """Tests sorting algorithms on a reversed sorted list"""
        arr = [5, 4, 3, 2, 1]
        sorted_arr, num_swaps = self.sorting_alg([5, 4, 3, 2, 1])
        self.assertEqual(sorted_arr, [5, 4, 3, 2, 1])
        self.assertTrue(self.is_sorted(sorted_arr))

    def test_random(self):
        """Tests a random list of nums"""
        arr = [3, 4, 2, 7, 9, 1]
        sorted_arr, num_swaps = self.sorting_alg(arr)
        self.assertTrue(self.is_sorted(sorted_arr))

class TestBubble(SortingTestFactory, unittest.TestCase):
    """Test class for the bubble sort algorithm."""
    def setUp(self):
        """Set up the bubble sort algorithm for testing."""
        super().setUp(bubble_sort)

class TestInsertion(SortingTestFactory, unittest.TestCase):
    """Test class for the insertion sort algorithm."""
    def setUp(self):
        super().setUp(insertion_sort)

class TestSelection(SortingTestFactory, unittest.TestCase):
    """Test class for the selection sort algorithm."""
    def setUp(self):
        super().setUp(selection_sort)

if __name__ == "__main__":
    unittest.main()
