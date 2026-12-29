class Solution(object):
    def rotate(self, matrix):
        n = len(matrix)
        rows = [i[:] for i in matrix]
        for i in range(n):
            for j in range(n):
                matrix[i][j] = rows[n-j-1][i]
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        