class Solution:
    def fourSumCount(self, nums1: list[int], nums2: list[int], nums3: list[int], nums4: list[int]) -> int:
        freq = {}
        for x in nums1:
            for y in nums2:
                freq[x+y] = freq.get(x+y,0) +1
        
        ans  = 0

        for x in nums3:
            for y in nums4:
                target = -(x+y)

                check = freq.get(target,0)
                
                ans+= check
                    
        return ans
                
