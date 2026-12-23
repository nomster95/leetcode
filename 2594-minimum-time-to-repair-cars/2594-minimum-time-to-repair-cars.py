from math import isqrt
class Solution:
    def repairCars(self, ranks: list[int], cars: int) -> int:
        low = 1
        high = min(ranks)*cars*cars

        while low<high:
            mid = (low+high)//2
            total = 0
            for r in ranks:
                total+=isqrt(mid//r)


            if total>=cars:
                high = mid
            else:
                low = mid+1

        return low              
        