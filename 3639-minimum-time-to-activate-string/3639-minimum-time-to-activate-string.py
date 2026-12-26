class Solution:
    def check(self,s,mid,order,k):
        n = len(s)
        lst  = list(s)
        for i in range(mid+1):
            lst[order[i]] = "*"


        count = (n*(n+1))//2
        start = -1
        end = -1
        i = 0
        while i<len(lst):
            if lst[i]!="*":
                start = i
                end = i
                while end<len(lst) and lst[i]!="*":
                    end+=1
                    i+=1

                val = end-start
                count-=(val*(val+1))//2
            else:
                i+=1
                start = -1
                end = -1

                
        if count>=k:
            return True
        else:
            return False    
        
    def minTime(self, s: str, order: List[int], k: int) -> int:
        n = len(s)
        if (n*(n+1))//2<k:
            return -1
        low = 0
        high = n-1


        while low<high:
            mid = (low+high)//2

            if self.check(s,mid,order,k):
                high = mid
            else:
                low = mid+1

        return low            


        