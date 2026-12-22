# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.vNode(root, -1000000001, 1000000001)
    
    def vNode(self, node: Optional[TreeNode], lower, upper):
        if not node:
            return True
        
        if not (lower < node.val < upper):
            return False

        return self.vNode(node.left, lower, node.val) and self.vNode(node.right, node.val, upper)

        
        
        