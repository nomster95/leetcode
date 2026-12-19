class Solution:
    def minimumOperationsToWriteY(self, grid: List[List[int]]) -> int:
        Y = []
        not_Y = []
        n = len(grid)
        for i in range(n):
            for j in range(n):
                if i==j and i+j<n:
                    Y.append(grid[i][j])
                elif i+j==n-1 and j>i:
                    Y.append(grid[i][j])
                elif j==n//2 and i>j:
                    Y.append(grid[i][j])
                else:
                    not_Y.append(grid[i][j])

        freq_Y = {0:0,1:0,2:0}
        freq_not_Y = {0:0,1:0,2:0}
        for x in Y:
            freq_Y[x]+=1

            

        for y in not_Y:
            freq_not_Y[y]+=1
            
        
        max_keep = 0
        for a in range(3):
            for b in range(3):
                if a==b:
                    continue

                keep = freq_Y[a] + freq_not_Y[b]
                max_keep = max(max_keep,keep)


        return n*n - max_keep            


        