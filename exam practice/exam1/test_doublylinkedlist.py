import unittest
from doublylinkedlist import Node, DoublyLinkedList

class Test_Node(unittest.TestCase):
    def test_init(self):
        """Tests initization of Node object"""
        node = Node(8)
        self.assertEqual(node.item, 8)
        self.assertEqual(node.prev, None)
        self.assertEqual(node.link, None)
    
    def test_eq(self):
        """Tests __eq__ method"""
        node1 = Node(8)
        node2 = Node(8)
        self.assertEqual(node1, node2)

    def test_repr(self):
        """Tests string representation"""
        node = Node(8, 7, 9)
        expected = "Node(8, 7, 9)"
        self.assertEqual(repr(node), expected)

class TestDoublyLinkedList(unittest.TestCase):
    def test_init(self):
        """Tests init of DLL object"""
        DLL = DoublyLinkedList()
        self.assertEqual(len(DLL), 0)
        self.assertEqual(DLL.get_head(), None)
        self.assertEqual(DLL.get_tail(), None)

        DLL2 = DoublyLinkedList(range(10))
        self.assertEqual(len(DLL2), 10)
        self.assertEqual(DLL2.get_head(), 0)
        self.assertEqual(DLL2.get_tail(), 9)

    def test_add_first(self):
        """Tests add_first method"""
        DLL = DoublyLinkedList()
        for i in range(10):
            DLL.add_first(i)
            self.assertEqual(len(DLL), i + 1)
            self.assertEqual(DLL.get_head(), i)
            self.assertEqual(DLL.get_tail(), 0)

    def test_add_last(self):
        """Tests add_last method"""
        DLL = DoublyLinkedList()
        for i in range(10):
            DLL.add_last(i)
            self.assertEqual(len(DLL), i + 1)
            self.assertEqual(DLL.get_head(), 0)
            self.assertEqual(DLL.get_tail(), i)
    
    def test_remove_first(self):
        """Test remove_first method"""
        DLL = DoublyLinkedList(range(10))
        for i in range(len(DLL)):
            self.assertEqual(DLL.remove_first(), i)
            self.assertEqual(len(DLL), 10 - (i + 1))
            self.assertEqual(DLL.get_head(), i + 1 if i < 9 else None)
            self.assertEqual(DLL.get_tail(), 9 if i < 9 else None)

    def test_remove_empty(self):
        """Tests if removing from empty list returns error"""
        DLL = DoublyLinkedList()
        
        with self.assertRaises(RuntimeError):
            DLL.remove_first()


unittest.main()