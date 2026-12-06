class Solution(object):
    def strStr(self, haystack, needle):
        n = len(needle)
        i =0
        j =0
        k = 0
        while i < len(haystack) and j < n:
            if needle[j] == haystack[i]:
                i+= 1
                j+=1                
                continue
            else:
                i = i - j +1
                j= 0 
        else:
            if(j == n):
                return i-n
            else:
                return -1
        
        

        
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        