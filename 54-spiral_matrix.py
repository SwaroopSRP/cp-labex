class Solution:
    def spiralOrder(self, matrix):
        res = []
        while matrix:
            res += matrix.pop(0)                # top row
            if matrix and matrix[0]:
                for row in matrix:              # right column
                    res.append(row.pop())
            if matrix:
                res += matrix.pop()[::-1]       # bottom row reversed
            if matrix and matrix[0]:
                for row in matrix[::-1]:        # left column upwards
                    res.append(row.pop(0))
        return res
