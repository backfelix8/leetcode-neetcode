# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if not root:
            return False
        candidate = [root]
        found = False

        while not found:
            curr = candidate[-1]

            if (p.val < curr.val and curr.val < q.val) or (q.val < curr.val and curr.val < p.val):
                found = True
            
            elif p.val == curr.val or q.val == curr.val:
                found = True

            elif p.val < curr.val and q.val < curr.val:
                candidate.append(curr.left)
            else:
                candidate.append(curr.right)
        
        return candidate[-1]

