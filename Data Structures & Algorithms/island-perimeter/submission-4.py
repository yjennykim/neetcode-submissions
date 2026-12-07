class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        perim = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    for dx, dy in [(0,1), (0,-1), (1,0), (-1,0)]:
                        if dx+i < 0 or dx+i >= len(grid) or dy+j < 0 or dy+j >= len(grid[0]) or grid[dx+i][dy+j] == 0:
                            perim += 1
        
        return perim
