class Solution:
    def rec(self,i,nums,colors,dp):
        #base case
        if i>=len(nums):
            return 0

        if dp[i]!=-1:
            return dp[i]

        #take case
        if i<len(colors)-1 and colors[i]==colors[i+1]:
            take = nums[i] + self.rec(i+2,nums,colors,dp)
        else:
            take = nums[i] + self.rec(i+1,nums,colors,dp)

        #not take case
        not_take = self.rec(i+1,nums,colors,dp)

        dp[i] = max(take,not_take)
        return dp[i]        
        


    def rob(self, nums: List[int], colors: List[int]) -> int:
        n = len(nums)
        dp = [-1]*(n)
        return self.rec(0,nums,colors,dp)


        