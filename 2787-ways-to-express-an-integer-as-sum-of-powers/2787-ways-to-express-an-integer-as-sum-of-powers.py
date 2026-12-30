class Solution:
    def rec(self,i,amt,nums,dp):
        #base case
        if amt==0:
            return 1 
        elif i<0 and amt>0:
            return 0


        if dp[i][amt]!=-1:
            return dp[i][amt]


        # take case
        if nums[i]<=amt:
            take = self.rec(i-1,amt-nums[i],nums,dp)
        else:
            take = 0
                
        #not take
        not_take = self.rec(i-1,amt,nums,dp)

        dp[i][amt] = take + not_take
        return dp[i][amt]


    def numberOfWays(self, n: int, x: int) -> int:
        arr = []
        mod = 10**9 + 7
        for i in range(1,n+1):
            if i**x>n:
                break

            arr.append(i**x)

        n1 = len(arr)    

        dp = [[-1 for j in range(n+1)] for i in range(n1)]  

        ans = self.rec(n1-1,n,arr,dp)
        return ans%mod  



        

        