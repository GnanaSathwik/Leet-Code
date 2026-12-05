class Solution(object):
    def romanToInt(self, s):
        n = len(s)
        r = 0
        for i in range(n):
            if( s[i] == "I"):
                r +=1
            elif s[i] == "V" and i!=0 and s[i -1] == "I":
                r += 3
            elif s[i] == "V" :
                r += 5
            elif s[i] == "X" and i!=0 and s[i -1] == "I" :
                r += 8
            elif s[i] == "X" :
                r += 10
            elif s[i] == "L" and i!=0 and s[i -1] == "X":
                r += 30
            elif s[i] == "L" :
                r += 50
            elif s[i] == "C" and i!=0 and s[i -1] == "X":
                r += 80
            elif s[i] == "C" :
                r += 100
            elif s[i] == "D" and i!=0 and s[i -1] == "C":
                r += 300
            elif s[i] == "D" :
                r += 500
            elif s[i] == "M" and i!=0 and s[i -1] == "C":
                r += 800
            elif s[i] == "M" :
                r += 1000
        
        return r
        

            

        """
        :type s: str
        :rtype: int
        """

        