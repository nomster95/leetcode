class Solution:
    def rec(self,i,nums,dp):
        if i>=len(nums):
            return 0

        if dp[i]!=-1:
            return dp[i]

        #take case
        take = nums[i]+self.rec(i+2,nums,dp)
        #not take
        not_take = self.rec(i+1,nums,dp)

        dp[i] = max(take,not_take)

        return dp[i]

    def rob(self, nums: list[int]) -> int:
        if len(nums)==1:
            return nums[0]
        dp = [-1]*len(nums)
        first = self.rec(0,nums[1:],dp[1:])
        second = self.rec(0,nums[:len(nums)-1],dp[:len(dp)-1])
        return max(first,second)
        