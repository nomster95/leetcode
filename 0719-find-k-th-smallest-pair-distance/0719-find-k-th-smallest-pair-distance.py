class Solution:
    def pairs(self,nums,mid):
        count = 0
        i,j = 0,1
        while i<len(nums)-1:
            if j<len(nums) and nums[j]-nums[i]<=mid:
                j+=1
            else:
                count+=(j-i-1)
                i+=1
                j = max(j,i+1)

        count+=(j-i-1)        

        return count            

    def smallestDistancePair(self, nums: list[int], k: int) -> int:
        nums.sort()
        low = 0
        high = nums[-1]-nums[0]
        while low<high:
            mid = (low+high)//2

            count = self.pairs(nums,mid)
            if count>=k:
                high = mid
            else:
                low = mid+1

        return low            



        