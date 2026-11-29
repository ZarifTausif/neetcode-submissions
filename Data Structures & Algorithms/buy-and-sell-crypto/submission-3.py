class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0
        
        minimum=prices[0]
        profit=0
        for p in prices[1:]:
            if p<minimum:
                minimum=p
            elif p-minimum>profit:
                profit=p-minimum
        return profit