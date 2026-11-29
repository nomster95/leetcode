class Solution:
    def kthSmallestPrimeFraction(self, arr: List[int], k: int) -> List[int]:
        ans = []
        n = len(arr)
        for i in range(n):
            for j in range(i+1,n):
                ans.append((arr[i],arr[j]))

        res = sorted(ans,key = lambda x:x[0]/x[1])  

        final =  res[k-1]
        return [final[0],final[1]]      
        