class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        

        def backtrack(r, c, grid):
            if r < 0 or r > len(grid) - 1:
                return
            
            if c < 0 or c > len(grid[0]) - 1:
                return 

            if grid[r][c] == '0':
                return 
            
            grid[r][c] = '0'
            backtrack(r - 1, c, grid)
            backtrack(r + 1, c, grid)
            backtrack(r, c - 1, grid)
            backtrack(r, c + 1, grid)

        count = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == '1':
                    count += 1
                    backtrack(r, c, grid)

        return count

                
            
            