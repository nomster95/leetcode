class Solution:
    def dfs(self,i,adjList,visited):
        visited[i] = True

        for x in adjList[i]:
            if not visited[x]:
                self.dfs(x,adjList,visited)

    def numberOfComponents(self, properties: List[List[int]], k: int) -> int:
        n = len(properties)
        adjList = []
        ans = 0
        for _ in range(n):
            adjList.append([])

        sets = [set(p) for p in properties]    

        for i in range(n):
            for j in range(i+1,n):
                if len(sets[i]&sets[j])>=k:
                    
                    adjList[i].append(j)
                    adjList[j].append(i)

        visited = [False]*n
        for idx in range(n):
            if not visited[idx]:
                self.dfs(idx,adjList,visited)
                ans+=1   


        return ans                     
            