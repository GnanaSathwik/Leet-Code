class Solution(object):
    def divide(self, dividend, divisor):
        n = abs(dividend)
        d = abs(divisor)
        sign = 1
        if (dividend < 0) != (divisor < 0):
            sign = -1
        c = 1  
        r = 0
        while n >= d:
            b = d
            d = d << 1
            if n >= d:
                c = c << 1
                continue
            else:
                n -= b
                d = abs(divisor)
                r += c
                c = 1
                continue
        
        if r > 2147483647 and sign > 0:
            r = 2147483647
        elif r > 2147483648 and sign < 0:
            r = 2147483648     
        return -r if sign< 0 else r

        """
        :type dividend: int
        :type divisor: int
        :rtype: int
        """
        