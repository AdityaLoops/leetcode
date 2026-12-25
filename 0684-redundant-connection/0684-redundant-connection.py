class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        n = len(edges)
        parent = list(range(n+1))
        size = [1] * (n+1)

        def find(x):
            if x == parent[x]:
                return x
            parent[x] = find(parent[x])
            return parent[x]
        
        def union(x,y):
            px, py = find(x),find(y)
            if px == py:
                return False
            if size[px] < size[py]:
                parent[px] = py
                size[py] += size[px]
            else:
                parent[py] = px
                size[px] += size[py]
            return True
        
        for x, y in edges:
            if not union(x,y):
                return [x,y]
        return []