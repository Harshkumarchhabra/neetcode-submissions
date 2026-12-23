class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows,cols=len(board),len(board[0])
        safe=set()

        def dfs(r,c,safe):
            if r<0 or r>=rows or c<0 or c>=cols:
                return
            if (r,c) in safe:
                return
            if board[r][c]!='O':
                return
            safe.add((r,c))
            dfs(r+1,c,safe)
            dfs(r,c+1,safe)
            dfs(r-1,c,safe)
            dfs(r,c-1,safe)
        for r in range(rows):
            dfs(r,0,safe)
            dfs(r,cols-1,safe)
        for c in range(cols):
            dfs(0,c,safe)
            dfs(rows-1,c,safe)
        for r in range(rows):
            for c in range(cols):
                if (r,c) not in safe and board[r][c]=='O':
                    board[r][c]='X'