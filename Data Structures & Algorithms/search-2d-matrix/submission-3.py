class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        t_rows = 0
        t_cols = 0
        for num in matrix:
            t_rows += 1
        t_cols = len(matrix[0])
        i = 0
        j = (t_rows * t_cols)-1
        while i <= j:
            mid = (i+j)//2
            row = mid // t_cols
            col = mid % t_cols
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] < target:
                i = mid + 1
            else:
                j = mid - 1
        
        return False