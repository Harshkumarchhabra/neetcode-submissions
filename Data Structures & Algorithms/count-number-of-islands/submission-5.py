class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row,col=len(grid),len(grid[0])
        seen=set()
        count=0
        def dfs(row,col):
            if row<0 or row>=len(grid) or col<0 or col>=len(grid[0]):
                return
            if (row,col) in seen:#have i already saw this cell?
                return
            if grid[row][col] == '0':
                return 
            seen.add((row,col))
            dfs(row+1,col)
            dfs(row,col+1)
            dfs(row-1,col)
            dfs(row,col-1)
        for i in range(row):
            for j in range(col):
                if grid[i][j] =='1' and (i,j) not in seen:
                    dfs(i,j)
                    count+=1
        return count