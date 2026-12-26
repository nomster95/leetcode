class Solution:
    def subAtMost(self,nums,k):
        l,r,count = 0,0,0
        freq = {}
        while r<len(nums):
            if nums[r] not in freq:
                freq[nums[r]] = 1
            else:
                freq[nums[r]]+=1

            while len(freq)>k:
                freq[nums[l]]-=1
                if freq[nums[l]]==0:
                    del freq[nums[l]]

                l+=1

            count+=(r-l+1)
            r+=1

        return count

    def medianOfUniquenessArray(self, nums: List[int]) -> int:
        low = 1
        high = len(set(nums))
        n = len(nums)
        M = (n*(n+1))//2
        median = (M+1)//2


        while low<high:
            mid = (low+high)//2

            count = self.subAtMost(nums,mid)

            if count>=median:
                high = mid
            else:
                low = mid+1

        return low
                    
        