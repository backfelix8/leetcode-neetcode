"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        equivalents = {}
        old_dummy = head

        while old_dummy:
            old_val = old_dummy.val
            node = Node(x = old_val)

            equivalents[old_dummy] = node

            old_dummy = old_dummy.next
        
        old_dummy = head
        
        while old_dummy:
            old_next = old_dummy.next
            old_random = old_dummy.random

            if old_next != None:
                equivalents[old_dummy].next = equivalents[old_next]
            if old_random != None:
                equivalents[old_dummy].random = equivalents[old_random]

            old_dummy = old_dummy.next
        
        return equivalents[head]






            

        
