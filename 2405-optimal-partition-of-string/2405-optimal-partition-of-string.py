class Solution:
    def partitionString(self, s: str) -> int:
        n = len(s)
        l,r = 0,0
        freq  = {}
        ans = 1
        while r<n:
            freq[s[r]] = freq.get(s[r],0) +1
            if freq[s[r]]>1:
                while l<r:
                    freq[s[l]]-=1
                    if freq[s[l]] == 0:
                        del freq[s[l]]
                    l+=1
                ans+=1
            r+=1
        return ans
