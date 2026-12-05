class Solution(object):
    def longestCommonPrefix(self, strs):
        short = min(strs, key = len)
        min_len = len(short)
        if min_len == 0:
            return ""
        
        count = 0 

        for i in range(min_len):
            b = 0
            for s in strs:
                if(s[i] != short[i]):
                    b = 1
                    break
                
            if b:
                break
            count +=1
        
        return short[0:count]
                    
        

        
        """
        :type strs: List[str]
        :rtype: str
        """
        