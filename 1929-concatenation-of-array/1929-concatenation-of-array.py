class Solution(object):
    def getConcatenation(self, nums):
        ans =  nums
        ans.extend(nums)
        return ans
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        