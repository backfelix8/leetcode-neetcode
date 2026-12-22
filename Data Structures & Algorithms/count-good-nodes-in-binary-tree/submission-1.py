# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = 0
        stack = [(root, root.val)]

        while stack:
            curr, curr_max = stack.pop()

            if curr:
                if curr_max <= curr.val:
                    res += 1
                if curr.left:
                    stack.append((curr.left, max(curr_max, curr.left.val)))
                if curr.right:
                    stack.append((curr.right, max(curr_max, curr.right.val)))
        
        return res

