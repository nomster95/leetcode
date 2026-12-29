class Solution:
    def rec(self,i,amount,nums,dp):
        #base case
        if amount==0:
            return 0
        elif i>=len(nums) and amount>0:
            return float('-inf')

        if dp[i][amount]!=-1:
            return dp[i][amount]

        #take
        if nums[i]>amount:
            take = float('-inf')
        else:
            take = 1 + self.rec(i+1,amount-nums[i],nums,dp)

        # not take
        not_take = self.rec(i+1,amount,nums,dp)

        dp[i][amount] = max(take,not_take)

        return dp[i][amount]           

    def lengthOfLongestSubsequence(self, nums: List[int], target: int) -> int:
        n = len(nums)
        dp = [[-1 for j in range(target+1)] for i in range(n)]

        ans = self.rec(0,target,nums,dp)
        if ans==float('-inf'):
            return -1

        return ans    

        