class Solution(object):
    def maxArea(self, height):
        l = 0 
        r = len(height) - 1
        maxi = 0
        while l < r:
            maxi = max(maxi, self.area(l,r,height))
            if height[l] > height[r]: 
                r -= 1 
            else: 
                l+=1
        
        return maxi


    def area(self, l,r,height) :
        return ((r - l) * (min(height[r], height[l])))
        """
        :type height: List[int]
        :rtype: int
        """
        