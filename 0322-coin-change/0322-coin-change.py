class Solution:
    def rec(self,i,amt,coins,dp):
        #base case
        if amt==0:
            return 0 
        elif i==0:
            if amt%coins[i]==0:
                return amt//coins[0]
            else:
                return float('inf')    



        if dp[i][amt]!=-1:
            return dp[i][amt]


        # take case
        if coins[i]<=amt:
            take = 1 + self.rec(i,amt-coins[i],coins,dp)
        else:
            take = float('inf')
                
        #not take
        not_take = self.rec(i-1,amt,coins,dp)

        dp[i][amt] = min(take,not_take)
        return dp[i][amt]     
    def coinChange(self, coins: list[int], amount: int) -> int:
        n = len(coins)
        dp = [[-1 for j in range(amount+1)] for i in range(n)]

        ans =  self.rec(n-1,amount,coins,dp)
        return -1 if ans==float('inf') else ans

        