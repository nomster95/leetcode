class Solution:
    def maximalNetworkRank(self, n: int, roads: list[list[int]]) -> int:
        rank = 0
        indegree = [0]*n
        adjList = []
        for _ in range(n):
            adjList.append([])

        for a,b in roads:
            indegree[a]+=1
            indegree[b]+=1
            adjList[a].append(b)
            adjList[b].append(a)


        for i in range(len(indegree)):
            for j in range(i+1,len(indegree)):

                if j in adjList[i]:  
                    rank = max(rank,indegree[i]+indegree[j]-1)
                else:
                    rank =  max(rank,indegree[i]+indegree[j])    
                

        return rank              
        