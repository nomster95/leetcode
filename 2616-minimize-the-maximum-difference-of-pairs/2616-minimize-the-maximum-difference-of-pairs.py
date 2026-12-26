class Solution:
    def pairs(self,nums,mid,k):
        count = 0
        i = 0
        j = 1
        while i<len(nums) and j<len(nums):
            if nums[j]-nums[i]<=mid:
                count+=1
                i+=2
                j+=2
            else:
                i+=1
                j+=1

            if count>=k:
                return True

        return False                


    def minimizeMax(self, nums: List[int], p: int) -> int:
        nums.sort()
        low = 0
        high = nums[-1]-nums[0]

        while low<high:
            mid = (low+high)//2

            if self.pairs(nums,mid,p):
                high = mid
            else:
                low = mid+1

        return low


        