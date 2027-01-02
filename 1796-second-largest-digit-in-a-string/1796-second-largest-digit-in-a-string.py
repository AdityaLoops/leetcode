class Solution:
    def secondHighest(self, s: str) -> int:
        ans = -1
        mx = -1

        for x in s:
            if x.isdigit():
                x = int(x)
                if mx == x:
                    continue

                if x > mx:
                    ans = mx
                    mx = x
                elif x > ans:
                    ans = x
        return ans
