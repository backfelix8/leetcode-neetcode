# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        s_root = self.serializeTree(root)
        s_sub = self.serializeTree(subRoot)

        return s_sub in s_root

    def serializeTree(self, root):
        result = ""
        queue = [root]

        while queue:
            curr = queue.pop()
            if not curr:
                result += 'n'
                continue
            
            result += str(curr.val)
            
            queue.append(curr.left)
            queue.append(curr.right)
        
        return result