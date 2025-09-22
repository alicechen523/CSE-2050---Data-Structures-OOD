import unittest
from example import EvenList

class TestEvenList(unittest.TestCase):
    def testAdd(self):
        "Tests the add method of the EvenList class"
        test_list = EvenList()

        # test adding 4 and see if 4 is in the EvenList object
        test_list.add(4)
        #self.assertTrue()
        self.assertEqual(self._collection,[4])
        

unittest.main()