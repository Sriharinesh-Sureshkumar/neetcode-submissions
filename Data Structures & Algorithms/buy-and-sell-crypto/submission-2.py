class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mp = 0
        min_buy = prices[0]
        for sell in prices:
            mp = max(mp, sell - min_buy)
            min_buy = min(min_buy, sell)
        return mp