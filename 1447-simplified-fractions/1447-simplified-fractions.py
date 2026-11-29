class Solution:
    def gcd(self,a,b):
        while b!=0:
            a,b = b,a%b

        return a

    def simplifiedFractions(self, n: int) -> list[str]:
        ans = []
        for i in range(1,n):
            for j in range(i+1,n+1):
                if self.gcd(i,j)==1:
                    ans.append(f"{i}/{j}")

        return ans        
        