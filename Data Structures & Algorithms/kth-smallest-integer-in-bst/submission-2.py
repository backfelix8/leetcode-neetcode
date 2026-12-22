# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
    
        self.counter = k
        self.element = 0

        self.inorder(root)

        return self.element

    def inorder(self, node: Optional[TreeNode]):
        if not node:
            return
    
        self.inorder(node.left)
        
        if self.counter == 0:
            return
        
        self.counter -= 1

        if self.counter == 0:
            self.element = node.val
            return

        self.inorder(node.right)

        

        

