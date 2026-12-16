# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        p_queue = [p]
        q_queue = [q]

        while p_queue or q_queue:
            p_el = p_queue.pop()
            q_el = q_queue.pop()

            if (p_el and not q_el) or (q_el and not p_el):
                return False

            if not p_el and not q_el:
                continue

            if p_el.val != q_el.val:
                return False
            
            p_queue.append(p_el.left)
            p_queue.append(p_el.right)
            q_queue.append(q_el.left)
            q_queue.append(q_el.right)
        
        return True
            


