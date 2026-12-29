class Solution:
    def rec(self,i,cost,dp):
        if i>=len(cost):
            return 0

        if dp[i]!=-1:
            return dp[i]

        # take 
        take = cost[i] + min(self.rec(i+1,cost,dp),self.rec(i+2,cost,dp))
        
        dp[i] = take
        return dp[i]



    def minCostClimbingStairs(self, cost: list[int]) -> int:
        dp = [-1]*len(cost)
        first = self.rec(0,cost,dp)
        second = self.rec(1,cost,dp)

        return min(first,second)
        