class Solution(object):
    def shuffle(self, nums, n):
        return [nums[j] for i in range(n) for j in (i,n+i)]
        """
        :type nums: List[int]
        :type n: int
        :rtype: List[int]
        """
        