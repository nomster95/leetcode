class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        low = 1
        high = min(time)*totalTrips
        while low<high:
            mid = (low+high)//2

            trips = 0
            for t in time:
                trips+=(mid//t)

            if trips>=totalTrips:
                high = mid
            else:
                low = mid+1

        return low

        