class Solution:
    def distanceLimitedPathsExist(self, n: int, e: list[list[int]], queries: list[list[int]]) -> list[bool]:
        e.sort(key=lambda x: x[2])
        qs = sorted((lim, u ,v ,i) for i ,(u, v , lim) in enumerate(queries))
        parent = list(range(n))
        size = [1]*n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
        
        ans = [False]*len(qs)
        edge_i= 0
        m= len(e)

        for lim, u ,v ,id in qs:
            while edge_i<m and e[edge_i][2] < lim: 
                x,y,_=e[edge_i]
                union(x,y)
                edge_i+=1

            ans[id] = find(u)==find(v)
        return ans

