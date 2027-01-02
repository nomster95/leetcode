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
                        
    def minDistance(self, word1: str, word2: str) -> int:
        n = len(word1)
        m = len(word2)

        dp = [[-1 for j in range(m)] for i in range(n)]

        res = self.rec(0,0,word1,word2,dp)

        return len(word1)-res + len(word2)-res

        