class Solution:
    def replaceDigits(self, s: str) -> str:
        ans = ""
        ans+=s[0]
        n = len(s)
        for i in range(1,n):
            if s[i].isdigit():
                ans+=chr(ord(s[i-1]) - ord("a") + int(s[i]) + ord("a"))
            else:
                ans+=s[i]

        return ans            

        