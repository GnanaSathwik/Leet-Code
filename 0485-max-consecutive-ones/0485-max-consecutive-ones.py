class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        count = 0
        maxi = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                count += 1
            else:
                maxi = max(maxi, count)
                count = 0
            
        maxi = max(maxi, count)
        return maxi

            
        """
        :type nums: List[int]
        :rtype: int
        """
        