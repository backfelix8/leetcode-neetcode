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
        
        queue = [root]

        while queue:
            node = queue.pop()
            h_l = self.subtree_height(node.left)
            h_r = self.subtree_height(node.right)

            if abs(h_l - h_r) > 1:
                return False
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        return True

    def subtree_height(self, node: Optional[TreeNode]):
        if not node:
            return 0
        
        else:
            return 1 + max(self.subtree_height(node.left), self.subtree_height(node.right))