class Solution(object):
    def maxAreaOfIsland(self, grid):
        rows=len(grid)
        cols=len(grid[0])
        max_area=0
        def dfs(r,c):
            if r<0 or r>=rows or c<0 or c>=cols:
                return 0
            elif grid[r][c]==0:
                return 0
            grid[r][c]=0
            up=dfs(r-1,c)
            down=dfs(r+1,c)
            left=dfs(r,c-1)
            right=dfs(r,c+1)
            return 1+up+down+right+left
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1:
                    area=dfs(r,c)
                    max_area=max(max_area,area)
        return max_area

