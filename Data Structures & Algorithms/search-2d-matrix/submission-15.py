class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])
        print(COLS)

        l, r = 0, (ROWS*COLS)-1

        def alpha(i):
            return i//COLS, i%COLS

        # for j in range(ROWS*COLS):
        #     print(alpha(j)[0], alpha(j)[1])

        while l <= r:
            m = l + (r-l)//2

            row, col = alpha(m)
            if matrix[row][col] < target:
                l = m+1
            elif matrix[row][col] > target:
                r = m-1
            else:
                return True

        return False
