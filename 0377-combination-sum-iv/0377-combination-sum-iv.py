class Solution:
    def rec(self,amt,nums,dp):
        #base case
        if amt==0:
            return 1

        if dp[amt]!=-1:
            return dp[amt]

        ans = 0
        for x in nums:
            if x<=amt:
                ans+=self.rec(amt-x,nums,dp)

        dp[amt] = ans
        return dp[amt]               
    def combinationSum4(self, nums: list[int], target: int) -> int:
        dp = [-1]*(target+1)

        return self.rec(target,nums,dp)

        