class Solution:
    def rec(self,n,dp):
        if n==0:
            return 0
        if n==1 or n==2:
            return 1

        if dp[n]!=-1:
            return dp[n]    


        dp[n] = self.rec(n-1,dp)+self.rec(n-2,dp)+self.rec(n-3,dp)
        return dp[n]        
    
    def tribonacci(self, n: int) -> int:
        dp = [-1]*(n+1)

        return self.rec(n,dp)
        