# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        queue = [root]
        sub_queue = [subRoot]

        while queue:
            curr = queue.pop()
            if not curr:
                continue
            
            if curr.val == subRoot.val:
                similar = self.compare_trees(curr, subRoot)
                if similar:
                    return True
            
            queue.append(curr.left)
            queue.append(curr.right)

        return False

    def compare_trees(self, left, right):
        if left and not right or right and not left:
            return False
        
        if not left and not right:
            return True
        
        if left.val != right.val:
            return False

        return self.compare_trees(left.left, right.left) and self.compare_trees(left.right, right.right)
