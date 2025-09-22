import unittest
from simple_tree_functions import TreeNode, height, size, find_max, find_min, contains, in_order, pre_order, post_order
from higher_order_tree_functions import TreeNode, count_failures, tree_apply, tree_map

class Test_Tree_Functions(unittest.TestCase):
    def test_simple_tree_functions(self):
        """Tests the methods height, size, find_min, find_max, contains, in_order, pre_order, and post_order"""
        n1 = TreeNode(1, left = TreeNode(2))
        n4 = TreeNode(4, left = TreeNode(5), right = TreeNode(3))
        tree = TreeNode(0, left = n1, right = n4)

        self.assertEqual(height(tree), 2)
        self.assertEqual(size(tree), 6)
        self.assertEqual(find_min(tree), 0)
        self.assertEqual(find_max(tree), 5)
        self.assertTrue(contains(tree, 3))
        self.assertFalse(contains(tree, 6))

        self.assertEqual(in_order(tree), [2, 1, 0, 5, 4, 3])
        self.assertEqual(pre_order(tree), [0, 1, 2, 4, 5, 3])
        self.assertEqual(post_order(tree), [2, 1, 5, 3, 4, 0])

    def test_higher_order_tree_functions(self):
        """Tests the methods count_failures, tree_apply, and tree_map"""
        n1 = TreeNode(1, left = TreeNode(2))
        n4 = TreeNode(4, left = TreeNode(5), right = TreeNode(3))
        tree = TreeNode(0, left = n1, right = n4)

        #count failures
        self.assertEqual(count_failures(lambda x: x%2 == 0, tree), 3)
        self.assertEqual(count_failures(lambda x: x<4, tree), 2)
        self.assertEqual(count_failures(lambda x: x<0, tree), 6)

        #tree map
        another_tree = tree_map(lambda x: x**2, tree)
        self.assertEqual(in_order(another_tree), [4, 1, 0, 25, 16, 9])
        self.assertEqual(in_order(tree), [2, 1, 0, 5, 4, 3]) #original tree not mutated

        #tree apply
        tree_apply(lambda x: x**3, tree)
        self.assertEqual(in_order(tree), [8, 1, 0, 125, 64, 27])
        
unittest.main()