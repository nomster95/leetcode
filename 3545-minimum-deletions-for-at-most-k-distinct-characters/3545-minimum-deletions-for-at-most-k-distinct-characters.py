class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        ans = 0
        for x in s:
            if x not in freq:
                freq[x] = 1
            else:
                freq[x]+=1

        d = len(freq)        
        if d<=k:
            return 0

        sorts = sorted(freq.items() , key=lambda x: x[1])
        for i in range(d-k):
            ans+=sorts[i][1]


        return ans    




        