class Solution(object):
    def countAndSay(self, n):
        if n == 1:
            return "1"
        s = "1"
        for i in range(2, n+1):
            s = self.RLS(s)
        
        return s
    
    def RLS(self, s):
        r = ""
        count = 1
        for i in range(1,len(s)):
            if s[i] == s[i-1]:
                count +=1
            else:
                r += str(count) + s[i-1]
                count = 1
        
        r += str(count) + s[-1]

        return r  




        
        """
        :type n: int
        :rtype: str
        """
        