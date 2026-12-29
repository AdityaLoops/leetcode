class Solution:
    def maximumTastiness(self, price: list[int], k: int) -> int:
        price.sort()
        lo = 0
        hi = price[-1]
        ans = 0
        while lo<=hi:
            mid = lo + (hi-lo)//2
            cnt = 1
            ref = price[0]
            for x in price:
                if abs(ref-x)>=mid:
                    ref = x
                    cnt+=1
                    if cnt==k:
                        break
            if cnt==k: 
                ans = mid
                lo = mid+1
            else:
                hi = mid-1
        return ans
        