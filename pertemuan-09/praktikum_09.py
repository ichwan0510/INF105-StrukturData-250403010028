from custom_queue import LinkedQueue

class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self, root_data=None):
        self.root = TreeNode(root_data) if root_data is not None else None

    def get_height(self, node):
        if node is None:
            return -1
        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)
        return 1 + max(left_height, right_height)

    def count_nodes(self, node):
        if node is None:
            return 0
        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)

    def count_leaves(self, node):
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 1
        return self.count_leaves(node.left) + self.count_leaves(node.right)

    def preorder_traversal(self, node, result=None):
        if result is None:
            result = []
        if node is not None:
            result.append(node.data)
            self.preorder_traversal(node.left, result)
            self.preorder_traversal(node.right, result)
        return result

    def inorder_traversal(self, node, result=None):
        if result is None:
            result = []
        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.data)
            self.inorder_traversal(node.right, result)
        return result

    def postorder_traversal(self, node, result=None):
        if result is None:
            result = []
        if node is not None:
            self.postorder_traversal(node.left, result)
            self.postorder_traversal(node.right, result)
            result.append(node.data)
        return result

    def level_order_traversal(self):
        if self.root is None:
            return []
        result = []
        queue = LinkedQueue()
        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)

            if current.left is not None:
                queue.enqueue(current.left)
            if current.right is not None:
                queue.enqueue(current.right)

        return result

def build_tree_from_traversal(preorder_list, inorder_list):
    if not preorder_list or not inorder_list:
        return None

    root_val = preorder_list[0]
    root = TreeNode(root_val)

    mid_idx = inorder_list.index(root_val)

    root.left = build_tree_from_traversal(
        preorder_list[1:mid_idx + 1],
        inorder_list[:mid_idx]
    )
    root.right = build_tree_from_traversal(
        preorder_list[mid_idx + 1:],
        inorder_list[mid_idx + 1:]
    )

    return root

def calculate_total_size(node):
    if node is None:
        return 0
    left_size = calculate_total_size(node.left)
    right_size = calculate_total_size(node.right)
    return node.data + left_size + right_size


if __name__ == "__main__":
    tree = BinaryTree('A')
    tree.root.left = TreeNode('B')
    tree.root.right = TreeNode('C')
    tree.root.left.left = TreeNode('D')
    tree.root.left.right = TreeNode('E')
    tree.root.right.right = TreeNode('F')

    print("=== PROPERTI STRUKTURAL POHON ===")
    print("Tinggi Pohon      :", tree.get_height(tree.root))
    print("Jumlah Simpul     :", tree.count_nodes(tree.root))
    print("Jumlah Daun       :", tree.count_leaves(tree.root))

    print("\n=== HASIL TRAVERSAL ===")
    print("Pre-Order (NLR)   :", tree.preorder_traversal(tree.root))
    print("In-Order (LNR)    :", tree.inorder_traversal(tree.root))
    print("Post-Order (LRN)  :", tree.postorder_traversal(tree.root))
    print("Level-Order (BFS) :", tree.level_order_traversal())

    dir_tree = BinaryTree(0)
    dir_tree.root.left = TreeNode(0)
    dir_tree.root.right = TreeNode(0)
    dir_tree.root.left.left = TreeNode(2400)
    dir_tree.root.left.right = TreeNode(600)
    dir_tree.root.right.left = TreeNode(15000)

    print("\n=== STUDI KASUS SISTEM FILE ===")
    print("Total Ukuran Root :", calculate_total_size(dir_tree.root), "KB")

    pre_seq = ['A', 'B', 'D', 'E', 'C', 'F']
    in_seq = ['D', 'B', 'E', 'A', 'C', 'F']
    reconstructed_root = build_tree_from_traversal(pre_seq, in_seq)

    recon_tree = BinaryTree()
    recon_tree.root = reconstructed_root
    print("\n=== REKONSTRUKSI POHON ===")
    print("Post-Order Rekonstruksi :", recon_tree.postorder_traversal(recon_tree.root))