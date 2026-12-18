import unittest

from praktikum_09 import (
    BinaryTree,
    TreeNode,
    build_tree_from_traversal,
    calculate_total_size,
)


class TestBinaryTree(unittest.TestCase):
    def setUp(self):
        self.tree = BinaryTree("A")
        self.tree.root.left = TreeNode("B")
        self.tree.root.right = TreeNode("C")
        self.tree.root.left.left = TreeNode("D")
        self.tree.root.left.right = TreeNode("E")
        self.tree.root.right.right = TreeNode("F")

    def test_structural_properties(self):
        self.assertEqual(self.tree.get_height(self.tree.root), 2)
        self.assertEqual(self.tree.count_nodes(self.tree.root), 6)
        self.assertEqual(self.tree.count_leaves(self.tree.root), 3)

    def test_dfs_traversals(self):
        self.assertEqual(
            self.tree.preorder_traversal(self.tree.root),
            ["A", "B", "D", "E", "C", "F"],
        )
        self.assertEqual(
            self.tree.inorder_traversal(self.tree.root),
            ["D", "B", "E", "A", "C", "F"],
        )
        self.assertEqual(
            self.tree.postorder_traversal(self.tree.root),
            ["D", "E", "B", "F", "C", "A"],
        )

    def test_bfs_traversal(self):
        self.assertEqual(
            self.tree.level_order_traversal(),
            ["A", "B", "C", "D", "E", "F"],
        )

    def test_tree_reconstruction(self):
        reconstructed_root = build_tree_from_traversal(
            ["A", "B", "D", "E", "C", "F"],
            ["D", "B", "E", "A", "C", "F"],
        )
        rebuilt = BinaryTree()
        rebuilt.root = reconstructed_root
        self.assertEqual(
            rebuilt.postorder_traversal(rebuilt.root),
            ["D", "E", "B", "F", "C", "A"],
        )

    def test_total_directory_size(self):
        directory = BinaryTree(0)
        directory.root.left = TreeNode(0)
        directory.root.right = TreeNode(0)
        directory.root.left.left = TreeNode(2400)
        directory.root.left.right = TreeNode(600)
        directory.root.right.left = TreeNode(15000)
        self.assertEqual(calculate_total_size(directory.root), 18000)

    def test_empty_tree(self):
        empty_tree = BinaryTree()
        self.assertEqual(empty_tree.get_height(None), -1)
        self.assertEqual(empty_tree.count_nodes(None), 0)
        self.assertEqual(empty_tree.count_leaves(None), 0)
        self.assertEqual(empty_tree.level_order_traversal(), [])

    def test_queue_underflow_not_part_of_tree(self):
        # Memastikan pohon kosong tidak memicu operasi dequeue.
        self.assertEqual(BinaryTree().level_order_traversal(), [])


if __name__ == "__main__":
    unittest.main()
