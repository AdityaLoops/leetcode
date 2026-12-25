class Solution:
    def equationsPossible(self, e: list[str]) -> bool:
        n = len(e)
        parent = list(range(26))
        size = [1]*26
       
        def find(x: int) -> int:
            if x!=parent[x]:
                parent[x] = find(parent[x])
            return parent[x]
        def union(x: int, y: int)-> bool:
            px, py = find(x), find(y)
            if px == py:
                return False
            if size[px] < size[py]:
                parent[px] = py
                size[py] += size[px]
            else:
                parent[py] = px
                size[px]+= size[py]
            return True

        for i in range(len(e)):
            a,b,c,d = e[i]
            if b == "=":
                a = ord(a) - ord('a')
                d = ord(d) - ord('a')

                union(a,d)
            
        for i in range(len(e)):
            a,b,_,d = e[i]
            a = ord(a) - ord('a')
            d = ord(d) - ord('a')
            if b == "!":
                if find(a) == find(d):
                    return False
        return True


                

            