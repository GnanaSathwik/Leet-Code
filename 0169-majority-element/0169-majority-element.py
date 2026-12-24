class Solution(object):
    def majorityElement(self, nums):
        arr = list(set(nums))
        count = [nums.count(i) for i in arr]
        
        return arr[count.index(max(count))]
        """
        :type nums: List[int]
        :rtype: int
        """
        