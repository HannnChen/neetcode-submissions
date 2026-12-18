class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        earn = 0
        for i in range(len(prices)):
            for j in prices[i:]:
                if prices[i] - j < earn :
                    earn = prices[i] - j
        
        return -earn