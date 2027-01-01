class Solution:
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:
        nums.sort()
        ans = 0
        def count(target : int)-> int:
            left = 0
            right  = len(nums)-1
            cnt =0
            while left < right:
                if nums[left]+nums[right]>target:
                    right-=1
                else:
                    cnt +=right-left
                    left+=1
            return cnt
        l = count(upper)
        r = count(lower-1)
        return l-r
