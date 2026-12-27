class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        self.grid = grid
        self.ROWS = len(grid)
        self.COLS = len(grid[0])
        max_island = 0

        for i in range(self.ROWS):
            for j in range(self.COLS):
                if self.grid[i][j] == 1:
                    max_island = max(max_island, self.dfs(i, j))
        
        return max_island

    def dfs(self, row, col):
        if row < 0 or col < 0 or row >= self.ROWS or col >= self.COLS or self.grid[row][col] != 1:
            return 0

        self.grid[row][col] = 0

        return 1 + self.dfs(row - 1, col) + self.dfs(row + 1, col) + self.dfs(row, col + 1) + self.dfs(row, col - 1) 