class Solution:
    def rec(self,i,j,txt1,txt2,dp):
        if i>=len(txt1) or j>=len(txt2):
            return 0

        if dp[i][j]!=-1:
            return dp[i][j]

        ans = 0
        if txt1[i]==txt2[j]:
            ans = ord(txt1[i]) + self.rec(i+1,j+1,txt1,txt2,dp)
        else:
            ans = max(self.rec(i,j+1,txt1,txt2,dp),self.rec(i+1,j,txt1,txt2,dp))

        dp[i][j] = ans
        return dp[i][j]
    def minimumDeleteSum(self, s1: str, s2: str) -> int:
        n = len(s1)
        m = len(s2)
        ascii_sum = 0
        for i in range(n):
            ascii_sum+=ord(s1[i])

        for j in range(m):
            ascii_sum+=ord(s2[j])

        dp = [[-1 for j in range(m)] for i in range(n)]

        return ascii_sum - 2*self.rec(0,0,s1,s2,dp)        
        