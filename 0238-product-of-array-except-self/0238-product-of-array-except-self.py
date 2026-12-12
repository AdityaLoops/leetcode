class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        premul = 1
        rndm = 1
       
        cnt =0
        for x in nums:
            rndm*=x
            if x == 0:
                cnt+=1
                continue
            premul*=x
        if cnt>1:
            return [0]*n
        ans =[]

      
        for i in range(n):
            if nums[i] == 0:
                ans.append(premul)
            else:
                ans.append(rndm//nums[i])

        return ans
