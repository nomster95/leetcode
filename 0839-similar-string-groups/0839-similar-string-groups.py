class Solution:
    def dfs(self,i,adjList,visited):
        visited[i] = True
        for x in adjList[i]:
            if not visited[x]:
                self.dfs(x,adjList,visited)
    def numSimilarGroups(self, strs: list[str]) -> int:
        n = len(strs)
        adjList = []
        count = 0
        for _ in range(n):
            adjList.append([])


        visited = [False]*n

        for i in range(n):
            x = strs[i]
            for j in range(n):
                if i==j:
                    continue
                y = strs[j]
                diff = 0
                x_char = []
                y_char = []
                similar = True
                for ch in range(len(x)):
                    if x[ch]!=y[ch]:
                        diff+=1
                        x_char.append(x[ch])
                        y_char.append(y[ch])
                        if diff>2:
                            similar = False

                if similar:
                    if diff==0 or sorted(x_char)==sorted(y_char):
                        adjList[i].append(j)
                        adjList[j].append(i)


        for i in range(n):
            if not visited[i]:
                self.dfs(i,adjList,visited)
                count+=1    


        return count                    



                


                        


        