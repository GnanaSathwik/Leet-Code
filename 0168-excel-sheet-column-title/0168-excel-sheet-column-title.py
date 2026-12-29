class Solution(object):
    def convertToTitle(self, columnNumber):
        r = ""
        while columnNumber > 0:
            columnNumber -= 1 
            d = columnNumber % 26
            columnNumber //= 26
            r += chr(d + 65)
        return r[::-1]
        """
        :type columnNumber: int
        :rtype: str
        """
        