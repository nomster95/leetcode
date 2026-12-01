import heapq
class Solution:
    def mincostToHireWorkers(self, quality: list[int], wage: list[int], k: int) -> float:
        pairs = []
        for i in range(len(wage)):
            pairs.append(((wage[i]/quality[i]),quality[i]))

        p = sorted(pairs, key=lambda x:x[0])

        h = []
        totalQuality = 0
        min_cost = float('inf')
        for x,y in p:
            totalQuality+=y
            heapq.heappush(h,-y)

            if len(h)>k:
                max_quality = -heapq.heappop(h)
                totalQuality-=max_quality

            if len(h)==k:
                min_cost = min(min_cost,totalQuality*x)


        return min_cost            

        