class Solution(object):
    def generate(self, numRows):
        if numRows == 1:
            return [[1]]
        
        r = [[1]]
        s = [1]
        for i in range(2,numRows+1):
            arr = [0]*i
            arr[0] = arr[-1] = 1
            if i == 2:
                s = arr
                r.append(s)
                continue
            for j in range(1,i-1):
                arr[j] = s[j-1] + s[j]
            s = arr
            r.append(s)
            

        return r   
        """
        :type numRows: int
        :rtype: List[List[int]]
        """
        