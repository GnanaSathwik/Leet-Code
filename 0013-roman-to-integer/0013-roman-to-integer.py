class Solution(object):
    def romanToInt(self, s):
        n = len(s)
        r = 0

        D = {"I": 1 , "V": 5, "X": 10 ,"L": 50 ,"C": 100 ,"D": 500 ,"M": 1000}
        for i in range(n):
            r += D[s[i]]
            if i !=0 and D[s[i-1]] < D[s[i]] :
                r -= D[s[i-1]]*2
        return r
        

            

        """
        :type s: str
        :rtype: int
        """

        