class Solution(object):
    def isValid(self, s):
        if len(s) % 2 != 0:
            return False
        n = len(s)

        stack = []
        for i in s:
            if i == '(':
                stack.append(')')
            elif i == '{':
                stack.append('}')
            elif i == '[':
                stack.append(']')
            elif i in "}])":
                if not stack:
                    return False
                ch = stack.pop()
                if ch == i:
                    continue
                else:
                    return False
            else:
                return False

        return len(stack) == 0


                
                

        
        
        """
        :type s: str
        :rtype: bool
        """
        