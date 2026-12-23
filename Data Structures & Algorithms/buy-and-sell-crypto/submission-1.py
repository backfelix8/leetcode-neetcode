class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        p_max = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                p_max = max(p_max, prices[r] - prices[l])
            else:
                l = r
            r += 1
        
        return p_max