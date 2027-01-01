from collections import Counter
class Solution:
    def takeCharacters(self, s: str, k: int) -> int:
        freq = Counter(s)
        l,r = 0,0
        n = len(s)
        if k == 0:
            return 0
        if len(freq) <3:
            return -1
        for val in freq.values():
            if val<k:
                return -1
        ans = 0

        while r< n:
            ch = s[r]
            freq[ch] = freq[ch]-1
            
           
            while freq.get(ch,0) < k:
                freq[s[l]] = freq.get(s[l],0) +1
                l+=1
            ans = max(ans, r-l+1)
            r+=1
        return n-ans



