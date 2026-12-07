class Solution:
    def flowerGame(self, n: int, m: int) -> int:
        pairs = 0
        evenx = 0
        oddx = 0
        eveny = 0
        oddy = 0
        for i in range(1,n+1):
            if i%2==0:
                evenx+=1
            else:
                oddx+=1

        for j in range(1,m+1):
            if j%2==0:
                eveny+=1
            else:
                oddy+=1

        return (evenx*oddy)+(eveny*oddx)                        


        