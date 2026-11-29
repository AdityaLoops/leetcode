class Solution:
    def maxSatisfied(self, customers: list[int], grumpy: list[int], minutes: int) -> int:
            n = len(customers)
            ans = 0
            for i, x in enumerate(customers):
                if grumpy[i]==0:
                    ans+=x
            
            l, r = 0,0
            extra = 0
            fx = 0
            while r<n:
                if grumpy[r] == 1:
                    extra+=customers[r]
                if r - l>=minutes:
                    if grumpy[l] == 1:
                        extra-=customers[l]
                        
                    l+=1
                r+=1
                fx = max(extra, fx)
            return ans + fx

