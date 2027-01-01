import heapq
class Solution:
    def dijkstra(self,n,edges,source,target,mid,k):
        adjList = []
        for _ in range(n):
            adjList.append([])

        
        dist = [float('inf')]*(n)
        h = []
        heavy_count = 0
        for edge in edges:
            u = edge[0]
            v = edge[1]
            w = edge[2]

            
                    
            adjList[u].append([v,w])
            adjList[v].append([u,w])

        dist[source] = 0
        heapq.heappush(h,(dist[source],source))

        while h:
            d,u = heapq.heappop(h)

            if d>dist[u]:
                continue

            if u==target:
                return d<=k    

            for v,w in adjList[u]:
                cost = 1 if w>mid else 0
                new_dist = d + cost
        
                
                if new_dist<dist[v]:

                    dist[v] = new_dist
                    heapq.heappush(h,(dist[v],v))        
                
        return dist[target]<=k
        



            
    def minimumThreshold(self, n: int, edges: List[List[int]], source: int, target: int, k: int) -> int:
        low = 0
        high = 0 if len(edges)==0 else max(w for u,v,w in edges)

        if self.dijkstra(n,edges,source,target,high,k)==False:
            return -1

        while low<high:
            mid = (low+high)//2

            if self.dijkstra(n,edges,source,target,mid,k):
                high = mid
            else:
                low = mid+1

        return high

        