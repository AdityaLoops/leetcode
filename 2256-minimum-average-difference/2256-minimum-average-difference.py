class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        pref = [0]*n
        pref[0] = nums[0]
        for i in range(1,n):
            pref[i] = pref[i-1] +nums[i]
        ans = 1000000
        ret = n
        for i in range(n):
            s1 = int(pref[i]/(i+1))
            if i == n-1:
                s2 = 0
            else:
                s2 = int((pref[n-1] - pref[i])/(n-i-1))
            dif = abs(s1-s2)
            
            if dif < ans:
                ans=dif
                ret = i

        return ret