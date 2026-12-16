# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.dfs(root)[0]
    
    def dfs(self, root: Optional[TreeNode]):
        if not root:
            return (True, 0)
        
        left = self.dfs(root.left)
        right = self.dfs(root.right)

        if abs(left[1] - right[1]) > 1 or not left[0] or not right[0]:
            return (False, 1 + max(left[1], right[1]))
        
        return (True, 1 + max(left[1], right[1]))