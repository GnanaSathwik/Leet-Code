class Solution(object):
    def searchInsert(self, nums, target):
        return self.insert(nums, target, 0, len(nums) - 1)

    def insert(self, nums, t, start, end):
        if start > end:
            return start

        i = (start + end) // 2

        if nums[i] == t:
            return i

        # Your trick: check neighboring elements
        if i > 0 and nums[i - 1] < t < nums[i]:
            return i

        if i < len(nums) - 1 and nums[i] < t < nums[i + 1]:
            return i + 1

        if nums[i] > t:
            return self.insert(nums, t, start, i - 1)

        return self.insert(nums, t, i + 1, end)


        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        