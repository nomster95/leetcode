import heapq
class Solution:
    def minTime(self, n: int, edges: List[List[int]]) -> int:
        time = [float('inf')]*n
        adjList = []
        h = []
        for _ in range(n):
            adjList.append([])

        for edge in edges:
            x = edge[0]
            y = edge[1]
            start = edge[2]
            end = edge[3]

            adjList[x].append([y,start,end])

        k = 0
        time[k] = 0
        heapq.heappush(h,(time[k],k))

        while h:
            t , u = heapq.heappop(h)
            if t>time[u]:
                continue

            for v,start,end in adjList[u]:
                if t<=end:
                    if t<start:
                        new_time = start+1
                    else:
                        new_time = t+1

                    if new_time<time[v]:
                        time[v] = new_time
                        heapq.heappush(h,(new_time,v))


        if time[n-1]==float('inf'):
            return -1

        return time[n-1]






        