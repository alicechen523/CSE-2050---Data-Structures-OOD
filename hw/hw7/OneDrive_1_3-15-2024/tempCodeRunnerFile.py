def test_magic_mergesort(self):
        """Tests magic_mergesort"""
        #sorted list
        L = [1, 2, 3, 4, 5]
        magic_insertionsort(L, 1, 4)
        self.assertEqual(L, [1, 2, 3, 4, 5])

        #reversed sorted list
        L = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
        magic_mergesort(L, 2, 5)
        self.assertEqual(L, [9, 8, 5, 6, 7, 4, 3, 2, 1, 0])
