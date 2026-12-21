class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        count = 0
        streak = 1
        for i in range(len(nums)-1):
            if nums[i]==nums[i+1]:
                streak+=1
            else:
                streak = 1

            count+=streak

        return count+1           

        