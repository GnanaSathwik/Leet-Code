class Solution(object):
    def getRow(self, rowIndex):
        if rowIndex == 0:
            return [1]
        
        s = [1]

        for i in range(1 ,rowIndex+1):
            arr = [0]*(i+1)
            arr[0] = arr[-1] = 1
            for j in range(1,i):
                arr[j] = s[j-1] + s[j]
            s = arr
        
        return s
            

 
        """
        :type rowIndex: int
        :rtype: List[int]
        """
        