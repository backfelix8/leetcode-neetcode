class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        seen = set()

        slow = 0
        fast = 0

        end = False

        while not end:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if fast == slow:
                end = True
        
        end = False
        slow_2 = 0

        while not end:
            slow = nums[slow]
            slow_2 = nums[slow_2]

            if slow == slow_2:
                return slow

        
                

