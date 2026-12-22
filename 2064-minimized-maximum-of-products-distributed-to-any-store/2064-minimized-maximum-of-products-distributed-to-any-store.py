class Solution:
    def minimizedMaximum(self, n: int, quantities: list[int]) -> int:
        low = 1
        high = max(quantities)
        while low<high:
            mid = (low+high)//2
            shops = 0
            for q in quantities:
                shops+=ceil(q/mid)

            if shops<=n:
                high = mid
            else:
                low = mid+1

        return low                

        
        