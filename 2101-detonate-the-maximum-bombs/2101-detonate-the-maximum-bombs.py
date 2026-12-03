class Solution:
    def dfs(self,i,count,adjList,visited):
        visited[i] = True
        count[0]+=1
        for x in adjList[i]:
            if not visited[x]:
                self.dfs(x,count,adjList,visited)
      
        

    def maximumDetonation(self, bombs: list[list[int]]) -> int:
        n = len(bombs)
        adjList = []
        max_count = 1
        for _ in range(n):
            adjList.append([])

        for i in range(n):
            for j in range(n):
                if j==i:
                    continue
                dx = bombs[i][0]-bombs[j][0]
                dy = bombs[i][1]-bombs[j][1]

                if (dx**2)+(dy**2)<=bombs[i][2]**2:
                    adjList[i].append(j)


        for i in range(n):
            visited = [False]*n
            count = [0]
            self.dfs(i,count,adjList,visited) 
            max_count = max(max_count,count[0])



        return max_count    


        