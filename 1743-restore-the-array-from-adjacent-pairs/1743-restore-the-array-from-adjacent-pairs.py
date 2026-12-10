class Solution:
    def dfs(self,i,adjList,visited,component):
        visited.add(i)
        component.append(i)
        for nei in adjList[i]:
            if nei not in visited:
                self.dfs(nei,adjList,visited,component)

        return component        

        
    def restoreArray(self, adjacentPairs: list[list[int]]) -> list[int]:
        freq = {}
        for pair in adjacentPairs:
            x = pair[0]
            y = pair[1]

            if x not in freq:
                freq[x] = 1
            else:
                freq[x]+=1

            if y not in freq:
                freq[y] = 1
            else:
                freq[y]+=1

        n = len(freq)        

        for ch in freq:
            if freq[ch]==1:
                start = ch
                break

        adjList = {}
        for x in freq:
            adjList[x] = []
        

        visited = set()
        for edge in adjacentPairs:
            x = edge[0]
            y = edge[1]

            adjList[x].append(y)
            adjList[y].append(x)

        component = []    

        return self.dfs(start,adjList,visited,component)    



        