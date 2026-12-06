class Solution(object):
    def removeElement(self, nums, val):
        n = nums.count(val)
        if n==0:
            return len(nums)
        else:
            for i in range(n):
                nums.remove(val)
            return len(nums)
    

        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        