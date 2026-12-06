class Solution(object):
    def lengthOfLastWord(self, s):
        s = s.strip()
        lst = s.split()
        return len(lst[-1])

        """
        :type s: str
        :rtype: int
        """
        