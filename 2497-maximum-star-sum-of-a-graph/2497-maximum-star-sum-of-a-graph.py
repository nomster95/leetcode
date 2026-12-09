import heapq
class Solution:
    def maxStarSum(self, vals: list[int], edges: list[list[int]], k: int) -> int:
        adjList = []
        max_sum = float('-inf')
        n = len(vals)
        for _ in range(n):
            adjList.append([])

        for edge in edges:
            x = edge[0]
            y = edge[1]
            adjList[x].append(y)
            adjList[y].append(x)

        for i in range(n):
            node_sum = vals[i]
            stars = []
            for nei in adjList[i]:
                if vals[nei]>0:
                    heapq.heappush(stars,vals[nei])

                    if len(stars)>k:
                        heapq.heappop(stars)


            node_sum+=sum(stars)         

            

            max_sum = max(max_sum,node_sum)

        return max_sum            










        