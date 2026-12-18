class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        count = 0
        maxi = 0
        for i in nums:
            if i == 1:
                count += 1    
            else:
                maxi = max(maxi, count)
                count = 0
            
        return max(maxi,count)

            
        """
        :type nums: List[int]
        :rtype: int
        """
        