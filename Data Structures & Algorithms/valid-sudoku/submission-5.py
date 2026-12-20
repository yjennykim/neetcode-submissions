class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = {}
        cols = {}
        grids = {}
        for i in range(9):
            rows[i] = set()
            cols[i] = set()
            grids[i] = set()

        for i in range(len(board)):
            for j in range(len(board[0])):
                val = board[i][j]
                if val == '.':
                    continue
                if val in rows[i] or i<0 or i>=len(board): return False
                if val in cols[j] or j<0 or j>=len(board[0]): return False

                grid_id = (i // 3) * 3 + (j // 3)
                if val in grids[grid_id]: return False
                
                rows[i].add(val)
                cols[j].add(val)
                grids[grid_id].add(val) 
        
        return True