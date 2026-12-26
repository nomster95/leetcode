class Solution:
    def split(self,nums,mid):
        k = 1
        sums = 0
        for i in range(len(nums)):
            if sums+nums[i]>mid:
                k+=1
                sums = nums[i]
            else:
                sums+=nums[i]

        return k
                    
    def splitArray(self, nums: list[int], k: int) -> int:
        low = max(nums)
        high = sum(nums)

        while low<high:
            mid = (low+high)//2

            count = self.split(nums,mid)

            if count<=k:
                high = mid
            else:
                low = mid+1

        return low            
        