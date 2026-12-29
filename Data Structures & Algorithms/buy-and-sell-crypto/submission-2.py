class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minm = 10005
        ans = 0
        for i in range(len(prices)):
            ans = max(ans, prices[i] - minm)
            minm = min(minm, prices[i])
        
        return ans