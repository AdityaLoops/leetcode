class Solution:
    def maximumRemovals(self, s: str, p: str, removable: list[int]) -> int:
        n = len(s)
        lo = 0
        hi = len(removable)

        def valid(x:int) ->bool:
            i,j = 0,0
            rmv = set(removable[:x])
            while i<n and j<len(p):
                if i in rmv:
                    i+=1
                elif s[i]==p[j]:
                    j+=1
                    i+=1
                else:
                    i+=1
                
            return j == len(p)
        ans = 0
        while lo<=hi:
            mid = lo + (hi-lo)//2

            if valid(mid):
                ans = mid
                lo=mid+1
            else:
                hi = mid-1
        return ans
