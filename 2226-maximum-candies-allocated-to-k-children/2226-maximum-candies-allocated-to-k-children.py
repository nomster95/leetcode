class Solution:
    def maximumCandies(self, candies: list[int], k: int) -> int:
        if sum(candies)<k:
            return 0

        low = 1
        high = max(candies)
        while low<high:
            mid = (low+high+1)//2
            children = 0
            for child in candies:
                children+=child//mid

            if children>=k:
                low = mid
            else:
                high = mid-1

        return low                    
        