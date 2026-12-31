import heapq
class Solution:
    def dijkstra(self,n,edges,active,mid):
        dist = [float('inf')]*n
        h = []

        adjList = []
        for _ in range(n):
            adjList.append([])

        for edge in edges:
            u = edge[0]
            v = edge[1]
            w = edge[2]

            if u  in active and v  in active and w>=mid:
                adjList[u].append([v,w])
               
        k = 0
        dist[k] = 0
        heapq.heappush(h,(dist[k],k))

        while h:
            d,u = heapq.heappop(h)
            if d>dist[u]:
                continue

            for v,w in adjList[u]:
                if w>=mid:
                    if d + w < dist[v]:
                        dist[v] = d + w
                        heapq.heappush(h,(dist[v],v))


        if dist[n-1]==float('inf'):
            return -1

        return dist[n-1]




    def findMaxPathScore(self, edges: List[List[int]], online: List[bool], k: int) -> int:
        n = len(online)
        active = set()
        low = 0
        high = 0

        for i in range(n):
            if online[i]:
                active.add(i)

        for x in edges:
            u = x[0]
            v = x[1]
            w = x[2]

            if u in active and v in active:
                high = max(high,w)

        check =  self.dijkstra(n,edges,active,0)
        if check==-1 or check>k:
            return -1
            



        while low<high:
            mid = (low+high+1)//2

            cost = self.dijkstra(n,edges,active,mid)
            if cost!=-1 and cost<=k:
                low = mid
            else:
                high = mid-1


        return low        






        

        

        