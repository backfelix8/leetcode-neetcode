class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        self.grid = grid
        self.ROWS = len(grid)
        self.COLS = len(grid[0])

        islands = 0
        for i in range(self.ROWS):
            for j in range(self.COLS):
                if self.grid[i][j] == '1':
                    self.dfs(i, j)
                    islands += 1
        
        return islands

    def dfs(self, row, col):
        if row >= self.ROWS or col >= self.COLS or row < 0 or col < 0 or self.grid[row][col] != '1':
            return
        
        self.grid[row][col] = '0'

        self.dfs(row + 1, col)
        self.dfs(row - 1, col)
        self.dfs(row, col + 1)
        self.dfs(row, col - 1)
