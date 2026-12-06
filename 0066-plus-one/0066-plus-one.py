class Solution(object):
    def plusOne(self, digits):
        s = digits[-1] + 1
        digits[-1] = s % 10
        c = s//10

        for i in range(len(digits)-2, -1, -1):
            s = digits[i] + c
            digits[i] = s % 10
            c = s//10
        
        if c:
            digits.insert(0,c)
        
        return digits
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        