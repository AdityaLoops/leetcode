from collections import deque
class Solution:
    def continuousSubarrays(self, nums: List[int]) -> int:
        l,r = 0,0
        n= len(nums)

        maxq = deque()
        minq = deque()

        def push(r: int) -> None:
            num = nums[r]
            while maxq and nums[maxq[-1]] <= num:
                maxq.pop()
            maxq.append(r)
            while minq and nums[minq[-1]] >= num:
                minq.pop()
            minq.append(r)
        def expire(l:int) -> None:
            while maxq and maxq[0] <= l:
                maxq.popleft()
            while minq and minq[0] <= l:
                minq.popleft()
        ans =0
        while r < n:
            push(r)
            while abs(nums[maxq[0]] - nums[minq[0]]) >2:
                expire(l)
                l+=1 
            ans += r-l+1
                
            r+=1
        return ans



        


