class Solution:
    def removeStones(self, stones: list[list[int]]) -> int:
        n = len(stones)
        parent = list(range(n))
        size = [1]*n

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
        
        row_owner = {}
        col_owner = {}

        for i, (r,c) in enumerate(stones):
            if r in row_owner:
                union(i, row_owner[r])
            else:
                row_owner[r] = i
            if c in col_owner:
                union(i, col_owner[c])
            else:
                col_owner[c] = i
        
        groups={}
        for i in range(n):
            root = find(i)
            groups[root]= groups.get(root,0)+1
        ans =0
        for val in groups.values():
            print(val)
            ans+= val-1
        del groups,col_owner, row_owner
        return ans