class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        mp = 0
        for j in range(len(prices)):
            if prices[j] < prices[i]:
                i = j
            p = prices[j] - prices[i]
            mp = max(p, mp)
        return mp