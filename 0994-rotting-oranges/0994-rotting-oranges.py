class Solution(object):
    def orangesRotting(self, grid):
        from collections import deque
        queue=deque()
        fresh=0
        rows=len(grid)
        cols=len(grid[0])
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==2:
                    queue.append((r,c))
                elif grid[r][c]==1:
                    fresh+=1
        minute=0
        directions=[(-1,0),(1,0),(0,-1),(0,1)]
        while queue and fresh>0:
            for _ in range(len(queue)):
                r,c=queue.popleft()
                for dr,dc in directions:
                    nr=r+dr
                    nc=c+dc
                    if nr>=0 and nr<rows and nc>=0 and nc<cols and grid[nr][nc]==1:
                        grid[nr][nc]=2
                        fresh-=1
                        queue.append((nr,nc))
            minute+=1
        if fresh==0:
            return minute
        else:
            return -1

                   