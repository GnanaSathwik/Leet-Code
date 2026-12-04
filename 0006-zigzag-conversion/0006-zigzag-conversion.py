class Solution(object):
    def convert(self, s, numRows):
        if numRows == 1 or numRows >= len(s):
            return s

        arr = [[] for _ in range(numRows)]

        i = 0
        j = 0
        direction = "zig"

        for ch in s:

            arr[i].append(ch)

            if direction == "zig":
                if i == numRows - 1:
                    direction = "jag"
                    i -= 1
                    j += 1
                else:
                    i += 1

            else:
                if i == 0:
                    direction = "zig"
                    i += 1
                else:
                    i -= 1
                    j += 1

        result = ""

        for row in arr:
            result += "".join(row)

        return result

        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        