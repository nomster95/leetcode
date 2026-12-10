class Solution:
    def dfs(self,i,adjList,visited,component):
        visited[i] = True
        component.append(i)
        for nei in adjList[i]:
            if not visited[nei]:
                self.dfs(nei,adjList,visited,component)

    def countPairs(self, n: int, edges: list[list[int]]) -> int:
        adjList = []
        ans = 0
        visited = [False]*n
        for _ in range(n):
            adjList.append([])

        for edge in edges:
            x = edge[0]
            y = edge[1]

            adjList[x].append(y)
            adjList[y].append(x)


        for i in range(n):
            if not visited[i]:
                component = []
                self.dfs(i,adjList,visited,component)
                size = len(component)



                ans+=(size*(n-size))
                n-=size

        return ans














        