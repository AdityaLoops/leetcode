class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        l,r =0,0
        if 0 in nums:
            r = nums.index(0)
        else:
            return len(nums) -1
        if 1 not in nums:
            return 0
        ans = r-l
        r+=1
        while r< len(nums):
            
            if nums[r] == 0:
                while nums[l]!=0:
                    l+=1
                l+=1
            ans= max(ans, r-l)
            r+=1
        return min(ans, nums.count(1))


