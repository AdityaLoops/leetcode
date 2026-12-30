class Solution:
    def maximumBeauty(self, items: list[list[int]], queries: list[int]) -> list[int]:
        items.sort()
        presum = []
        prices =[]
        presum.append(items[0][1])
        prices.append(items[0][0])

        for i in range(1,len(items)):
            p,b = items[i]
            if p==prices[-1]:
                presum[-1] = max(presum[-1], b)
                continue
            prices.append(p)
            presum.append(max(presum[-1], b))
        
        output=[]
        
        for q in queries:
            lo = 0
            hi = len(prices)-1
            ans=0
            while lo<=hi:
                mid = lo + (hi - lo)//2

                if prices[mid]>q:
                    hi = mid-1
                else:
                    ans = presum[mid]
                    lo = mid+1
                
            output.append(ans)
        return output
