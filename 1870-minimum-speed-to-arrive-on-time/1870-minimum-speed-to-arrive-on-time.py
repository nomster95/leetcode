class Solution:
    def minSpeedOnTime(self, dist: list[int], hour: float) -> int:
        if hour<=(len(dist)-1):
            return -1
        low = 1
        high = 10**7
        while low<high:
            mid = (low+high)//2
            time = 0
            for x in range(len(dist)-1):
                time+=ceil(dist[x]/mid)

            time+=float(dist[-1]/mid)

            if time<=hour:
                high = mid
            else:
                low = mid+1

        
        
        return low     

              


        