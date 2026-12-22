class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        row,col=len(heights),len(heights[0])
        pacific,atlantic=set(),set()

        def dfs(r,c,visited,prevh):
            if r<0 or r>=row or c<0 or c>=col or (r,c) in visited or heights[r][c] <prevh:
                return
            visited.add((r,c))
            h=heights[r][c]
            dfs(r+1,c,visited,h)
            dfs(r,c+1,visited,h)
            dfs(r-1,c,visited,h)
            dfs(r,c-1,visited,h)
        for r in range(row):
            dfs(r,0,pacific,heights[r][0])#pacific
            dfs(r,col-1,atlantic,heights[r][col-1])#atlantic
        for c in range(col):
            dfs(0,c,pacific,heights[0][c])#pacific
            dfs(row-1,c,atlantic,heights[row-1][c])#atlantic
        return [[r,c] for r in range(row) for c in range(col) if (r,c) in pacific and (r,c) in atlantic ]