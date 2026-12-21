# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        queue = [root]

        while queue:
            vis = None

            for i in range(len(queue)):
                curr = queue.pop(0)
                if curr:
                    vis = curr
                    queue.append(curr.left)
                    queue.append(curr.right)

            if vis:
                res.append(vis.val)

        return res    
            
