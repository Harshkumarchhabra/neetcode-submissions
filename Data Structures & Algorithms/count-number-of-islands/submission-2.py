class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row,col=len(grid),len(grid[0])
        seen=set()
        count=0
        def dfs(row,col):
            if row<0 or col<0 or row>=len(grid) or col>=len(grid[0]):
                return
            elif grid[row][col]=='0':
                return
            elif (row,col) in seen:
                return
            seen.add((row,col))
            dfs(row+1,col)
            dfs(row,col+1)
            dfs(row-1,col)
            dfs(row,col-1)
        for i in range(row):
            for j in range(col):
                if (i,j) not in seen and grid[i][j]=='1':
                    count+=1
                    dfs(i,j)
            
        return count