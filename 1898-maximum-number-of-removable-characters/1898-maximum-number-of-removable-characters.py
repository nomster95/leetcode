class Solution:
    def check(self,s1,s2,k,removable):
        removed = set()
        for x in range(k):
            removed.add(removable[x])

        i,j = 0,0
        while i<len(s1):
            if s1[i]==s2[j] and i not in removed:
                i+=1
                j+=1
            else:
                i+=1

            if j==len(s2):
                return True

        return False                    


    def maximumRemovals(self, s: str, p: str, removable: list[int]) -> int:
        low = 0
        high = len(removable)

        while low<high:
            mid = (low+high+1)//2

            if self.check(s,p,mid,removable):
                low = mid
            else:
                high = mid-1

        return low  




        