class Solution(object):
    def mySqrt(self, x):
        low = 0 
        high = x
        while low <= high:
            mid = (low + high) // 2
            if ( mid * mid == x):
                return mid
            elif(mid*mid < x):
                low = mid+1
            elif(mid * mid > x):
                high = mid - 1
        return high
        

        """
        :type x: int
        :rtype: int
        """
        