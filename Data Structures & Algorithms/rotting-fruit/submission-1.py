class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row,col=len(grid),len(grid[0])
        queue=deque()
        fresh=0
        minutes=0
        directions=[(1,0),(-1,0),(0,1),(0,-1)]

        for i in range(row):
            for j in range(col):
                if grid[i][j]==2:
                    queue.append((i,j))
                elif grid[i][j]==1:
                    fresh+=1
        
        while queue and fresh>0:
            for i in range(len(queue)):
                r,c=queue.popleft()
                for dr,dc in directions:
                    nr,nc=r+dr,c+dc
                    if 0<=nr<row and 0<=nc<col and grid[nr][nc]==1:
                        grid[nr][nc]=2
                        fresh-=1
                        queue.append((nr,nc))
            minutes+=1
        return minutes if fresh==0 else -1