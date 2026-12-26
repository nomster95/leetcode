class Solution:
    def check(self,nums,mid,k):
        count = 0
        i = 0
        while i<len(nums):
            if nums[i]<=mid:
                count+=1
                i+=2
            else:
                i+=1

            if count>=k:
                return True

        return False        

    def minCapability(self, nums: List[int], k: int) -> int:
        low = min(nums)
        high = max(nums)

        while low<high:
            mid  = (low+high)//2

            if self.check(nums,mid,k):
                high = mid
            else:
                low = mid+1

        return low        




        