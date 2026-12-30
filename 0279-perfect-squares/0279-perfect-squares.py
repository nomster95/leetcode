class Solution:
    def rec(self,i,amt,nums,dp):
        if amt==0:
            return 0
        elif i==0:
            if amt%nums[0]==0:
                return amt//nums[0]
            else:
                return float('inf')

        if dp[i][amt]!=-1:
            return dp[i][amt]

        #take case
        if nums[i]<=amt:
            take = 1 + self.rec(i,amt-nums[i],nums,dp)
        else:
            take = float('inf')

        # not take case
        not_take = self.rec(i-1,amt,nums,dp)
        dp[i][amt] = min(take,not_take)

        return dp[i][amt]                        


    def numSquares(self, n: int) -> int:
        squares = []
        for i in range(1,isqrt(n)+1):
            squares.append(i*i)

        n1 = len(squares)    

        dp = [[-1 for j in range(n+1)] for i in range(n1)]   

        ans = self.rec(n1-1,n,squares,dp)
        return ans 

            
        