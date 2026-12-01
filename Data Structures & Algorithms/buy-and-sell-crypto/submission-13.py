class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #[7,1,5,3,6,4]
        maxp=0
        buy=0
        for i in range(1,len(prices)):
            profit=0
            if prices[i]>prices[buy]:
                profit=prices[i]-prices[buy]
                maxp=max(maxp,profit)
            elif prices[i]<prices[buy]:
                buy=i
        return maxp