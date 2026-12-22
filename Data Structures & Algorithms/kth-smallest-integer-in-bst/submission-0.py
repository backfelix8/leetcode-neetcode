# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.traversed_tree = []
        self.inorder(root)

        return self.traversed_tree[k - 1].val

    def inorder(self, node):
        if not node:
            return
        
        self.inorder(node.left)
        self.traversed_tree.append(node)
        self.inorder(node.right)