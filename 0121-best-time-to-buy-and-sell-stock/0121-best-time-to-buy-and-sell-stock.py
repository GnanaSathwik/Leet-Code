class Solution(object):
    def maxProfit(self, prices):
        if prices == sorted(prices, reverse = True) or (len(prices) == 1):
            return 0
        maxi = 0
        mini = prices[0]
        for i in range(1,len(prices)):
            maxi = max(maxi, prices[i] - mini)
            mini = min(mini,prices[i])           
        
        return maxi 


            
        """
        :type prices: List[int]
        :rtype: int
        """
        