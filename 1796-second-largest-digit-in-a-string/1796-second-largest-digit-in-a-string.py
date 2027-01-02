class Solution:
    def secondHighest(self, s: str) -> int:
        ans =-1
        mx = -1
        s= "".join(sorted(s))
        
        for x in s:
            if x.isdigit():
                x = int(x)
                if mx == x :
                    continue
                
                if x>mx:
                    ans = mx
                    mx =x        
        return ans