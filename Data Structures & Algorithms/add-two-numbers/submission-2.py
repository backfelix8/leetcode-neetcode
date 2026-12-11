# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        # in-place solution... actually not necessary for this task but memory-efficient
        
        dummy_l1 = l1
        dummy_l2 = l2
        return_l1 = False
        return_l2 = False
        tail_l1 = None
        tail_l2 = None

        carry = 0

        while dummy_l1 or dummy_l2:
            l1_val = dummy_l1.val if dummy_l1 else 0
            l2_val = dummy_l2.val if dummy_l2 else 0

            add = l1_val + l2_val + carry
            carry = add // 10
            add = add % 10
            
            if dummy_l1:
                dummy_l1.val = add
                tail_l1 = dummy_l1
            if dummy_l2:
                dummy_l2.val = add
                tail_l2 = dummy_l2
            
            if dummy_l1 and not dummy_l2:
                return_l1 = True
            elif dummy_l2 and not dummy_l1:
                return_l2 = True
            
            dummy_l1 = dummy_l1.next if dummy_l1 else None
            dummy_l2 = dummy_l2.next if dummy_l2 else None

        last_node = tail_l1 if return_l1 else tail_l2

        if carry > 0:
            carry_node = ListNode(val=carry)
            last_node.next = carry_node

        return l1 if return_l1 else l2




            




            
        