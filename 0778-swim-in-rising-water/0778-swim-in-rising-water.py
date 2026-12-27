class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n = len(grid)
        parent = list(range(n*n))
        size = [1]*(n*n)

        def find(x: int) -> int:
            if x!=parent[x]:
                parent[x] = find(parent[x])
            return parent[x]
        def union(x:int, y:int) -> bool:
            px, py = find(x), find(y)
            if py == px:
                return False
            if size[px] < size[py]:
                size[py]+= size[px]
                parent[px] = py
            else:
                size[px] += size[py]
                parent[py] = px
            return True
        level = []
        for i in range(n):
            for j in range(n):
                level.append((grid[i][j], i , j))
        level.sort()
        active = [[False]*n for _ in range(n)]

        for elev , r, c in level:
            curr_idx = r*n+c
            dr=[1,0,-1,0]
            dc=[0,1,0,-1]
            active[r][c] = True
            
            for i in range(4):
                nr = r+dr[i]
                nc = c+dc[i]
                if nr>=0 and nr <n and nc >=0 and nc< n and grid[nr][nc]<=elev:
                    # active[nr][nc] = True
                    union(curr_idx, nr*n+nc)

            if find(0) == find(n*n-1):
                return elev


        



