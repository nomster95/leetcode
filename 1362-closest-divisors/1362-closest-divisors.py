class Solution:
    def closestDivisors(self, num: int) -> list[int]:
        x = num+1
        y = num+2
        ans1 = [0,0]
        ans2 = [0,0]
        for i in range(1,int(sqrt(x))+1):
            if x%i==0:
                ans1[0] = i
                ans1[1] = x//i
                

        for i in range(1,int(sqrt(y))+1):
            if y%i==0:
                ans2[0] = i
                ans2[1] = y//i

        if ans1[1]-ans1[0]<ans2[1]-ans2[0]:
            return ans1
        else:
            return ans2                 



    




        