class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        row,col=len(grid),len(grid[0])
        maxarea=0
        seen=set()
        def dfs(row,col):
            if row<0 or row>=len(grid) or col<0 or col>=len(grid[0]):
                return 0
            if grid[row][col]==0:
                return 0
            if (row,col) in seen:
                return 0
            seen.add((row,col))

            return 1+dfs(row+1,col)+dfs(row,col+1)+dfs(row-1,col)+dfs(row,col-1)
        for i in range(row):
            for j in range(col):
                if (row,col) not in seen and grid[i][j] ==1:
                    maxarea=max(maxarea,dfs(i,j))
        return maxarea