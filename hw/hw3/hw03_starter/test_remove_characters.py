import unittest
from remove_characters import remove_characters

class Test_Remove_Characters(unittest.TestCase):
    def test_remove_chars(self):
        """Returns input but without the characters in remove"""
        
        #TEST 1
        input1 = "Alice Chen"
        remove1 = "AiCe"
        self.assertEqual(remove_characters(input1, remove1), "lc hn")

        #TEST 2
        input2 = "abowfsea"
        remove2 = "adwlad"
        self.assertEqual(remove_characters(input2, remove2), "bofse")

        #TEST 3
        input3 = "hi"
        remove3 = "hihello"
        self.assertEqual(remove_characters(input3, remove3), "")


unittest.main()
