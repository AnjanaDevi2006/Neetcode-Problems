class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minp = float('inf')
        maxp = 0
        for price in prices:
            maxp = max(maxp,price - minp)
            minp = min(minp,price)
        return maxp