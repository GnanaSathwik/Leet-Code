class Solution(object):
    def longestPalindrome(self, s):
        start = 0 
        end = 0
        n = len(s)

        for i in range(n):

            if n - i <= (end - start + 1)// 2:
                break

            len1 = self.expand(s , i,i)
            len2 = self.expand(s, i,i+1)
            l = max(len1,len2)

            if l > end - start + 1:
                start = i - (l-1) // 2 
                end = i + l //2
        return s[start : end+1]
    
    def expand(self , s,left,right):
        if left == 0 and left == right:
            return  
        while (left >= 0 and right < len(s) and s[left] == s[right]):
            left -=1
            right +=1
        
        return right - left -1
        """
        :type s: str
        :rtype: str
        """
        