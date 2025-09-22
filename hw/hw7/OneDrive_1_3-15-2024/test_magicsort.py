import unittest
from magicsort import MagicCase, INVERSION_BOUND
from magicsort import linear_scan, reverse_list, magic_insertionsort, magic_mergesort, magic_quicksort, magicsort

class Test_MagicSort(unittest.TestCase):
    def test_linear_scan(self):
        """Tests linear scan"""
        #sorted list
        L = [1, 2, 3, 4, 5]
        self.assertEqual(linear_scan(L), MagicCase.SORTED)

        #reverse sorted list
        L = [5, 4, 3, 2, 1]
        self.assertEqual(linear_scan(L), MagicCase.REVERSE_SORTED)

        #constant num inversions
        L = [1, 2, 3, 4, 6, 5]
        self.assertEqual(linear_scan(L), MagicCase.CONSTANT_NUM_INVERSIONS)
        
        #none of the above 
        L = [12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 1, 2]
        self.assertEqual(linear_scan(L), MagicCase.GENERAL)

    #####################################################################################################
    def test_reverse_list(self):
        """Checks if reverse_list method reverses input list"""
        L = [1, 2, 3, 4, 5]
        reverse_list(L)
        self.assertEqual(L, [5, 4, 3, 2, 1])

    #####################################################################################################
    def test_magic_insertionsort(self):
        """Tests magic_insertionsort"""
        #sorted list
        L = [1, 2, 3, 4, 5]
        magic_insertionsort(L, 1, 4)
        self.assertEqual(L, [1, 2, 3, 4, 5])

        #reversed sorted list
        L = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
        magic_insertionsort(L, 2, 5)
        self.assertEqual(L, [9, 8, 5, 6, 7, 4, 3, 2, 1, 0])

    #####################################################################################################
    def test_magic_mergesort(self):
        """Tests magic_mergesort"""
        #sorted list
        L = [1, 2, 3, 4, 5]
        magic_mergesort(L, 1, 4)
        self.assertEqual(L, [1, 2, 3, 4, 5])

        #reversed sorted list
        L = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
        magic_mergesort(L, 2, 5)
        self.assertEqual(L, [9, 8, 5, 6, 7, 4, 3, 2, 1, 0])

    #####################################################################################################
    def test_magic_quicksort(self):
        """Tests magic_quicksort"""
        #sorted list
        L = [1, 2, 3, 4, 5]
        magic_quicksort(L, 1, 4)
        self.assertEqual(L, [1, 2, 3, 4, 5])

        #reversed sorted list
        L = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
        magic_quicksort(L, 2, 5)
        self.assertEqual(L, [9, 8, 5, 6, 7, 4, 3, 2, 1, 0])

    #####################################################################################################
    def test_magic_sort(self):
        """Tests the hybrid sorting algorithm"""
        #reversed list
        L = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
        self.assertEqual(magicsort(L), {"reverse_list"})
        self.assertEqual(L, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9])

        #insertion sort
        L = [12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 1, 2]
        self.assertEqual(magicsort(L), {"magic_insertionsort"})
        self.assertEqual(L, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

        #merge, insertion, and quick sort
        L = list(range(10)) + list(reversed(range(10, 100)))
        self.assertEqual(magicsort(L), {'magic_quicksort', 'magic_mergesort', 'magic_insertionsort'})
        

unittest.main()
