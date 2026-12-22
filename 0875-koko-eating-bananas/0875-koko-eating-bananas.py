class Solution:
    def rate(self,arr,mid):
        total = 0
        for i in range(len(arr)):
            total+=ceil(arr[i]/mid)

        return total    
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)
        ans = float('inf')
        while low<=high:
            mid = (low+high)//2

            total_hrs = self.rate(piles,mid)
            if total_hrs<=h:
                ans = mid
                high = mid-1
            else:
                low = mid+1

        return ans            
        