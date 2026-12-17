class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_sp = 0
        b = prices[0]
        for i in prices:
            if i<b:
                b = i
            else:
                max_sp = max(max_sp,i-b)
        return max_sp