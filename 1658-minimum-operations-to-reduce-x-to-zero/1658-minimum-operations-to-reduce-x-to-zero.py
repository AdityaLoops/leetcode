class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        total = sum(nums)
        if x > total:
            return -1
        target = total - x

        l, r = 0,0
        currsum =0
        ans = 0
        flag = False
        while r<len(nums):
            currsum+= nums[r]
            r+=1
            while currsum >target:
                currsum-=nums[l]
                l+=1
            if currsum == target:
                flag = True
                ans = max(ans, r-l)
        if not flag:
            return -1
        return len(nums) - ans
            