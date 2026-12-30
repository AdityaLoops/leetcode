from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        cnt = Counter(arr)
        curr =0
        for ch in arr:
            if cnt[ch]==1:
                curr+=1
                if curr == k:
                    return ch
        return ""
