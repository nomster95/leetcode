class Solution:
    def minTrioDegree(self, n: int, edges: list[list[int]]) -> int:
        adjMatrix = [[-1]*n for i in range(n)]
        

        degree = [0]*(n)
        min_degree = float('inf')

        for edge in edges:
            x = edge[0]-1
            y = edge[1]-1

            degree[x]+=1
            degree[y]+=1

            adjMatrix[x][y] = 1
            adjMatrix[y][x] = 1

        for i in range(n):
            for j in range(i+1,n):
                for k in range(j+1,n):
                    if adjMatrix[i][j]==1 and adjMatrix[j][k]==1 and adjMatrix[k][i]==1:
                        curr_degree = degree[i] + degree[j] + degree[k] - 6
                        min_degree = min(min_degree,curr_degree)



        if min_degree==float('inf'):
            return -1

        return min_degree                    




        