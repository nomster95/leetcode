class Solution:
    def chalkReplacer(self, chalk: list[int], k: int) -> int:
        i = 0
        n = len(chalk)
        x = sum(chalk)
        if k>=x:
            k = k%x


        while True:
            if k<chalk[i]:
                return i
            else:
                k-=chalk[i]
                i+=1

            if i==n:
                i = 0 



        