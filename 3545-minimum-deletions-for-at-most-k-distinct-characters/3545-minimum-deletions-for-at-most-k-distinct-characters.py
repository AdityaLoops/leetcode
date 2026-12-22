class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        ans = 0
        for x in s:
            freq[x] = freq.get(x,0) +1
        while len(freq) >k:
            key = min(freq, key=freq.get)
            count= freq[key]
            del freq[key]
            ans+=count
        return ans
        