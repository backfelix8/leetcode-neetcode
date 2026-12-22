# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good = 0
        stack = [root]
        maxs = {root : root.val}

        while stack:
            curr = stack.pop()
            if curr:
                if curr.val >= maxs[curr]:
                    good += 1
                
                if curr.left:
                    maxs[curr.left] = max(maxs[curr], curr.left.val)
                if curr.right:
                    maxs[curr.right] = max(maxs[curr], curr.right.val)
                stack.append(curr.left)
                stack.append(curr.right)
        
        return good