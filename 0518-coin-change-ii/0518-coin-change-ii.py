class Solution:
    def rec(self,i,amt,coins,dp):
        #base case
        if amt==0:
            return 1
        elif i<0 and amt>0:
            return 0


        if dp[i][amt]!=-1:
            return dp[i][amt]    




        #take case
        if coins[i]>amt:
            take = 0
        else:    
            take = self.rec(i,amt-coins[i],coins,dp)

        #not take case
        not_take = self.rec(i-1,amt,coins,dp)    

        dp[i][amt] = take+not_take
        return dp[i][amt]

    def change(self, amount: int, coins: list[int]) -> int:
        n = len(coins)
        dp = [[-1 for j in range(amount+1)] for i in range(n)]

        return self.rec(n-1,amount,coins,dp)
        