import unittest
from linkedlist2 import Node, LinkedList

class TestNode(unittest.TestCase):
    def test_init(self):
        node1 = Node(8)
        self.assertEqual(node1.item, 8)
        self.assertEqual(node1.link, None)

    def test_repr(self):
        node1 = Node(8)
        self.assertEqual(repr(node1), "Node(8)")

class TestLinkedList(unittest.TestCase):
    def test_init(self):
        """Tests empty init"""
        LL1 = LinkedList()
        self.assertEqual(len(LL1), 0)
        self.assertEqual(LL1.get_head(), None)
        self.assertEqual(LL1.get_tail(), None)
    
    def test_add_last(self):
        """Tests add_last method"""
        LL1 = LinkedList()
        for i in range(10):
            LL1.add_last(i)
            self.assertEqual(len(LL1), i + 1)
            self.assertEqual(LL1.get_head(), 0)
            self.assertEqual(LL1.get_tail(), i)
    
    def test_non_empty(self):
        """Tests a non empty linked list """
        LL1 = LinkedList(range(10))
        self.assertEqual(len(LL1), 10)
        self.assertEqual(LL1.get_head(), 0)
        self.assertEqual(LL1.get_tail(), 9)

    def test_add_first(self):
        """Tests add_first method"""
        LL1 = LinkedList()
        for i in range(10):
            LL1.add_first(i)
            self.assertEqual(len(LL1), i + 1)
            self.assertEqual(LL1.get_head(), i)
            self.assertEqual(LL1.get_tail(), 0)

    def test_remove_first(self):
        """Tests remove_first method"""
        LL1 = LinkedList()
        for i in range(10):
            LL1.add_last(i)
        
        for i in range(len(LL1)):
            self.assertEqual(LL1.remove_first(), i)
            self.assertEqual(len(LL1), 10 - (i + 1))
            self.assertEqual(LL1.get_head(), i + 1 if i < 9 else None)
            self.assertEqual(LL1.get_tail(), 9 if i < 9 else None)
    
        with self.assertRaises(RuntimeError):
            LL1.remove_first()

    def test_remove_last(self):
        """Tests remove_last method"""
        LL1 = LinkedList()
        for i in range(10):
            LL1.add_first(i)
        
        for i in range(0, len(LL1), 1):
            self.assertEqual(LL1.remove_last(), i)
            self.assertEqual(len(LL1), 10 - (i + 1))
            self.assertEqual(LL1.get_head(), 9 if i < 9 else None)
            self.assertEqual(LL1.get_tail(), i + 1 if i < 9 else None)

        with self.assertRaises(RuntimeError):
            LL1.remove_last()

unittest.main()
