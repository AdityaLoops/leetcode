class Solution:
    def resultingString(self, s: str) -> str:
        n = len(s)
        st = []
        st.append(s[0])
        i=1
        while i < n:

            while st and i<n and min(abs(ord(st[-1]) - ord(s[i])), 26-abs(ord(st[-1]) - ord(s[i]))) ==1:
                st.pop()
                i+=1
                

            if i<n:
                
                st.append(s[i])
            i+=1

        ans = "".join(st)
        return ans
                