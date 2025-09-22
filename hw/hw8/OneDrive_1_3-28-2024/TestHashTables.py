import unittest, random
random.seed(658)
from SeparateChainingHashTable import SeparateChainingHashTable
from LinearProbingHashTable import LinearProbingHashTable

class TestHashTableFactory:
    def setUp(self, hashtable_class):
        self.hashtable = hashtable_class

    def test_put_get_sequential(self):
        """Iteratively add items, and test the different methods"""
        n = 10
        my_hashtable = self.hashtable()

        for i in range(n):
            #tests contains
            self.assertNotIn(i, my_hashtable)

            my_hashtable[i] = i+2 #adding to hash map

            #tests get method
            self.assertEqual(my_hashtable[i], i+2)
            #tests contains method
            self.assertIn(i, my_hashtable)
            #tests len method
            self.assertEqual(len(my_hashtable), i+1)

            #tests load factor
            load_factor = my_hashtable.get_loadfactor()
            self.assertTrue(0.5 <= load_factor <= 1.5)
            


    def test_put_get_remove_sequential(self):
        """Iteratively pop all keys and test methods"""
        n = 10
        my_hashtable = self.hashtable()

        #fill in hash table
        for i in range(n):
            my_hashtable[i] = i+2

        for i in range(n):
            #tests contains method
            self.assertIn(i, my_hashtable)

            #tests pop method
            value = my_hashtable.pop(i)

            #tests get/pop method
            self.assertEqual(value, i+2)

            #tests contains method
            self.assertNotIn(i, my_hashtable)


class TestSeparateChainingHashTable(TestHashTableFactory, unittest.TestCase):
    """Tests separate chaining"""
    def setUp(self):
        super().setUp(SeparateChainingHashTable)

class TestLinearProbingHashTable(TestHashTableFactory, unittest.TestCase):
    """Tests linear probing"""
    def setUp(self):
        super().setUp(LinearProbingHashTable)

    def test_maxloadfactor(self):
        """Tests if ValueError is raised when MAXLOADFACTOR >= 1"""
        with self.assertRaises(ValueError):
            LinearProbingHashTable(MAXLOADFACTOR=1.0)

if __name__ == '__main__':
    unittest.main()