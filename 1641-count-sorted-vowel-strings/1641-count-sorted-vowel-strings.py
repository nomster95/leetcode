class Solution:
    def factorial(self,n):
        if n==0 or n==1:
            return 1

        return n*factorial(n-1)

    def countVowelStrings(self, n: int) -> int:
        return self.factorial(n+4)//((self.factorial(4))*(self.factorial(n)))
        
        