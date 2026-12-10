import heapq
class Solution:
    def minimumTime(self, n: int, edges: List[List[int]], disappear: List[int]) -> List[int]:
        adjList = []
        h = []
        dist = [float('inf')]*n
        ans = [0]*n
        for _ in range(n):
            adjList.append([])

        for edge in edges:
            x = edge[0]
            y = edge[1]
            d = edge[2]

            adjList[x].append([y,d])
            adjList[y].append([x,d])

        seen = set()
        k = 0
        dist[k] = 0
        heapq.heappush(h,(dist[k],k))    

        while h:
            d,u = heapq.heappop(h)

            if d>dist[u]:
                continue

            for v,t in adjList[u]:
                if dist[u]+t<disappear[v] and dist[u]+t<dist[v]:
                    dist[v] = dist[u]+t
                    heapq.heappush(h,(dist[v],v))


        for i in range(n):
            if dist[i]==float('inf'):
                ans[i] = -1
            else:
                ans[i] = dist[i]

        return ans                         




        