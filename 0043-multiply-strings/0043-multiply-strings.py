class Solution(object):
    def multiply(self, num1, num2):
        if num1 == "0" or num2 == "0":
            return "0"

        n1 = len(num1)
        n2 = len(num2)

        res = [0] * (n1 + n2)

        for i in range(n1 - 1, -1, -1):
            for j in range(n2 - 1, -1, -1):

                d1 = int(num1[i])
                d2 = int(num2[j])

                product = d1 * d2 + res[i + j + 1]

                res[i + j + 1] = product % 10
                res[i + j] += product // 10

        result = "".join(map(str, res))

        return result.lstrip('0')
        """
        :type num1: str
        :type num2: str
        :rtype: str
        """
        