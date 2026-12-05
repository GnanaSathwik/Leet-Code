class Solution(object):
    def longestCommonPrefix(self, strs):
        r = ""
        v = sorted(strs)
        f = v[0]
        l = v[-1]
        for i in range(min(len(f), len(l))):
            if (f[i] != l[i]):
                break
            r+=f[i]
        
        return r

        
        """
        :type strs: List[str]
        :rtype: str
        """
        