# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = head
        len_list = 0

        while dummy:
            len_list += 1
            dummy = dummy.next

        new_head = ListNode(0, head)
        dummy = new_head

        for _ in range(len_list - n):
            dummy = dummy.next

        dummy.next = (dummy.next).next

        return new_head.next

        
         