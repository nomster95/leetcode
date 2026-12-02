class Solution:
    def dfs(self,i,adjList,visited,component):
        visited[i] = True
        component.append(i)

        for x in adjList[i]:
            if not visited[x]:
                self.dfs(x,adjList,visited,component)

    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        adjList = []
        res = list(s)
        for _ in range(n):
            adjList.append([])

        for edge in pairs:
            x = edge[0]
            y = edge[1]

            adjList[x].append(y)
            adjList[y].append(x)

        visited = [False]*n
        component = []
        for i in range(n):
            if not visited[i]:
                component = []
                self.dfs(i,adjList,visited,component)

                chars = []
                for ch in component:
                    chars.append(s[ch])

                chars.sort()
                component.sort()
                for j in range(len(chars)):
                    res[component[j]] = chars[j]


        return "".join(res)                











        