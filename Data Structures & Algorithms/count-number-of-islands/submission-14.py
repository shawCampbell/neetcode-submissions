class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        ROWS, COLS = len(grid), len(grid[0])

        direc = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        def dfs(i, j):
            if (i not in range(ROWS) or 
                j not in range(COLS) or 
                grid[i][j] == "0"):
                return
            
            grid[i][j] = "0"
            for di, dj in direc:
                dfs(i+di, j+dj)

        res = 0
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == "1":
                    dfs(i, j)
                    res += 1
        return res