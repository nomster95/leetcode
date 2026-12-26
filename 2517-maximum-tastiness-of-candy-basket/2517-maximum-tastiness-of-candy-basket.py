class Solution:
    def dist(self,nums,mid,k):
        count = 1
        last = nums[0]
        for i in range(1,len(nums)):
            if nums[i]-last>=mid:
                count+=1
                last = nums[i]

            if count>=k:
                return True

        return False            

    def maximumTastiness(self, price: list[int], k: int) -> int:
        price.sort()
        low = 1
        high = price[-1]-price[0]

        while low<=high:
            mid = (low+high)//2

            if self.dist(price,mid,k):
                low = mid+1
            else:
                high = mid-1

        return high            




        