class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m,n = len(land),len(land[0])
        ans = []

        def dfs(i,j):
            nonlocal max_x,max_y,min_x,min_y
            if i<0 or i>=m or j<0 or j>=n or land[i][j]!=1:
                return
            
            land[i][j] = 0

            max_x = max(max_x,i)
            max_y = max(max_y,j)
            min_x = min(min_x,i)
            min_y = min(min_y,j)

            dfs(i,j+1)  
            dfs(i+1,j)
            dfs(i,j-1)
            dfs(i-1,j)

        for i in range(m):
            for j in range(n):
                if land[i][j]==1:
                    max_x = i
                    max_y = j
                    min_x = i
                    min_y = j
                    dfs(i,j)
                    ans.append([min_x,min_y,max_x,max_y])



        return ans            




        