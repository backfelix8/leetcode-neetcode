# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 1. find middle of list
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # 2. reverse right part of list
        second = slow.next
        slow.next = None
        prev = None
        while second:
            suf = second.next
            second.next = prev
            prev = second
            second = suf
        
        # 3. reorder
        first = head
        second = prev

        while second:
            first_suc = first.next
            second_suc = second.next
            first.next = second
            second.next = first_suc
            second = second_suc
            first = first_suc
            

