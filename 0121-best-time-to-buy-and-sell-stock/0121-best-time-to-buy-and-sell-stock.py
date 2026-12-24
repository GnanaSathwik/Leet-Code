class Solution(object):
    def maxProfit(self, prices):

        maxi = 0
        mini = prices[0]
        for i in prices:
            if i<mini:
                mini = i
            elif i - mini > maxi:
                maxi = i- mini
        
        return maxi 

            
        """
        :type prices: List[int]
        :rtype: int
        """
        