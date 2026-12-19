class Solution(object):
    def findErrorNums(self, nums):
        n = len(nums)
        r = [0,0]
        arr = list(set(nums))
        for i in range(1,n+1):
            if i not in arr:
                r[1] = i
                break
        
        for i in nums:
            if nums.count(i) > 1:
                r[0] = i
                return r    

        """
        :type nums: List[int]
        :rtype: List[int]
        """
        