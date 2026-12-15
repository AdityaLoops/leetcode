class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        ans = [] 
        flag = n%2==0
        for i in range(1,n,2):
            ch = s[i-1]
            nx = ord(ch) + int(s[i])
            ans.append(s[i-1])
            ans.append(chr(nx))
        if not flag:
            ans.append(s[-1])
        ans = "".join(ans)
        return ans
