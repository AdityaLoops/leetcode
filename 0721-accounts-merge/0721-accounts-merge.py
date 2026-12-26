from collections import defaultdict
class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        n = len(accounts)
        parent = list(range(n))
        size = [1]*n

        def find(x: int) -> int:
            if x!=parent[x]:
                parent[x] = find(parent[x])
            return parent[x]
        def union(x:int, y: int) -> bool:
            px, py = find(parent[x]) , find(parent[y])
            if px == py:
                return False
            if size[px] < size[py]:
                size[py] += size[px]
                parent[px] = py
            else:
                size[px]+= size[py]
                parent[py] = px
            return True
        
        mp = {}
        group = defaultdict(list)
        for i in range(n):
            for mail in accounts[i][1:]:
                if mail in mp:
                    union(i, mp[mail])
                else:
                    mp[mail] = i
        ans = []
        for mail, id in mp.items():
            ultimatep = find(id)
            group[ultimatep].append(mail)
        for ulp, mails in group.items():
            ans.append([accounts[ulp][0]] + sorted(mails))
        return ans


