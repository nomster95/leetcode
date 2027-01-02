class Solution:
    def rec(self,i,j,txt1,txt2,dp):
        if i>=len(txt1) or j>=len(txt2):
            return 0

        if dp[i][j]!=-1:
            return dp[i][j]

        ans = 0
        if txt1[i]==txt2[j]:
            ans = 1 + self.rec(i+1,j+1,txt1,txt2,dp)
        else:
            ans = max(self.rec(i,j+1,txt1,txt2,dp),self.rec(i+1,j,txt1,txt2,dp))

        dp[i][j] = ans
        return dp[i][j]
                        
    def longestPalindromeSubseq(self, s: str) -> int:
        txt1 = s
        txt2 = s[::-1]
        n = len(txt1)
        m = len(txt2)

        dp = [[-1 for j in range(m)] for i in range(n)]

        return self.rec(0,0,txt1,txt2,dp)

        