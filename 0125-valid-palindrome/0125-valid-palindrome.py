class Solution(object):
    def isPalindrome(self, s):
        s = "".join(ch for ch in s if ch.isalnum())
        s = s.lower()
        return s == s[::-1]
        """
        :type s: str
        :rtype: bool
        """
         