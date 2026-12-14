class Solution(object):
    def maxArea(self, height):
        l = 0 
        r = len(height) - 1
        maxi = 0
        h = max(height)
        while l < r and ((r - l) * h) > maxi:
            area = (r - l) * min(height[r], height[l])
            maxi = max(maxi, area)
            if height[l] > height[r]: 
                r -= 1 
            else: 
                l+=1
        
        return maxi

        """
        :type height: List[int]
        :rtype: int
        """
        