class Solution:
    def minOperations(self, grid: list[list[int]], x: int) -> int:
        vals = []
        m,n = len(grid),len(grid[0])

        for i in range(m):
            for j in range(n):
                vals.append(grid[i][j])

        vals.sort()
        median = vals[len(vals)//2]
        ops = 0
        for ch in vals:
            if abs(ch-median)%x!=0:
                return -1

            ops+=(abs(ch-median)//x)


        return ops        

        