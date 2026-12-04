# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        dummy = head
        nodes = []
        while dummy:
            nodes.append(dummy)
            dummy = dummy.next

        l = 0
        r = len(nodes) - 1

        dummy = ListNode()

        while l < r:
            dummy.next = nodes[l]
            dummy = dummy.next
            l += 1

            dummy.next = nodes[r]
            dummy = dummy.next
            r -= 1

        if l == r:
            dummy.next = nodes[l]
            dummy = dummy.next
        
        dummy.next = None
