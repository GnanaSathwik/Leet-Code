class Solution(object):
    def findErrorNums(self, nums):
        n = len(nums)
        r = [0,0]
        arr = list(set(nums))
        dup = sum(nums) - sum(arr)
        original = n * (n+1) /2 - sum(arr)
        return [dup,original]
        
          

        """
        :type nums: List[int]
        :rtype: List[int]
        """
        