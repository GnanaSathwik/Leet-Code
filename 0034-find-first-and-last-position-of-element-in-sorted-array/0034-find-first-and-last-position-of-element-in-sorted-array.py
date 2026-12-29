class Solution(object):
    def searchRange(self, nums, target):
        l = 0
        r = len(nums) - 1
        res = -1
        while l <= r:
            m =(l + r) // 2
            if nums[m] == target:
                res = m
                r = m -1
            elif nums[m] < target:
                l = m + 1
            else:
                r = m - 1
        arr = []
        arr.append(res)
        if res == -1:
            arr.append(res)
            return arr
        
        count = 0

        l = res
        r = len(nums) - 1
        while l <= r:
            m =(l + r) // 2
            if nums[m] == target:
                res = m
                l = m + 1
            else:
                r = m - 1
        arr.append(res)
        return arr    
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        