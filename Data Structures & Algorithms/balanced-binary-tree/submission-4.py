# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        
        left = self.subtree_height(root.left)
        right = self.subtree_height(root.right)

        if abs(left - right) > 1:
            return False
        else:
            return self.isBalanced(root.left) and self.isBalanced(root.right)


    def subtree_height(self, node: Optional[TreeNode]):
        if not node:
            return 0
        
        else:
            return 1 + max(self.subtree_height(node.left), self.subtree_height(node.right))