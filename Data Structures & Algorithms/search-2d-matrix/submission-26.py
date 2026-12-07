class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = [row[0] for row in matrix]

        l,r = 0, len(rows) - 1
        while l < r:
            m = (l + r + 1) // 2
            if rows[m] > target:
                r = m - 1
            else:
                l = m

        if rows[l] == target: return True
        row = matrix[l]
        # print(row)
        l,r = 0, len(row)-1
        while l <= r:
            m = (l + r) // 2
            if row[m] > target:
                r = m - 1
            elif row[m] < target:
                l = m + 1
            else:
                return True
        
        return False
