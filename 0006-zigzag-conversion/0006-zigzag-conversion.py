class Solution(object):
    def convert(self, s, numRows):
        if numRows >= len(s) or numRows == 1:
            return s

        i = 0
        lst = ['']*numRows
        d = 1
        for ch in s:
            lst[i] += ch
            i += d
            if i == 0 or i == (numRows - 1):
                d *= -1
        
        return ''.join(lst)


        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        