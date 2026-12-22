class Solution:
    def minimumSize(self, nums: list[int], maxOperations: int) -> int:
        low = 1
        high = max(nums)

        while low<high:
            mid = (low+high)//2
            ops = 0
            for balls in nums:
                ops+=(ceil(balls/mid)-1)

            if ops<=maxOperations:
                high = mid
            else:
                low = mid+1

        return low                
        