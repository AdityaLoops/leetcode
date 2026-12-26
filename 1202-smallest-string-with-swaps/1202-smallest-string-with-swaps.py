from collections import defaultdict
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent= list(range(n))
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
        
        for x, y in pairs:
            union(x,y)
        
        pc = defaultdict(list)
        for i in range(n):
            pc[find(i)].append(s[i])
        for root in pc:
            pc[root].sort(reverse=True)
        ans = []
        for i in range(n):
            ans.append(pc[find(i)].pop())
        return "".join(ans)
