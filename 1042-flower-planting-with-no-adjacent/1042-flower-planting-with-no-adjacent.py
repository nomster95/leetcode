class Solution:
    def gardenNoAdj(self, n: int, paths: list[list[int]]) -> list[int]:
        adjList = []
        for _ in range(n+1):
            adjList.append([])

        for a,b in paths:
            adjList[a].append(b)
            adjList[b].append(a)

        flowers = [0]*(n+1)
        for i in range(1,n+1):
            used = set()
            for nei in adjList[i]:
                    used.add(flowers[nei])

            for flower in range(1,5):
                if flower not in used:
                    flowers[i] = flower
                    break


        return flowers[1:]                
                
        