class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        parent= list(range(n))
        size = [1]* n
    
        def find(x:int) ->int:
            if x!=parent[x]:
                parent[x] = find(parent[x])
            return parent[x]
        def union(x:int, y:int) ->bool:
            px, py = find(x), find(y)
            if py == px:
                return False
            if size[px] < size[py]:
                size[py] += size[px]
                parent[px] = py
            else:
                size[px]+= size[py]
                parent[py] = px
            return True
        extracons=0
        for u, v in connections:
            check = union(u,v)
            if not check:
                extracons+=1
        unique = set()
        for p in parent:
            x=find(p)
            unique.add(x)
        if extracons >= len(unique) -1:
            return len(unique) -1
        return -1