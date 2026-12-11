class Solution(object):
    def removeDuplicates(self, nums):
        count = 1 
        s = 1
        i = 1

        while i < len(nums):
            if nums[i] == nums[i -1]:
                
                count += 1
                
                if count > 2:
                    nums.pop(i)
                else:
                    s += 1
                    i += 1
            else:
                s += 1
                count = 1
                i += 1
            
        return s
        """
        :type nums: List[int]
        :rtype: int
        """
        