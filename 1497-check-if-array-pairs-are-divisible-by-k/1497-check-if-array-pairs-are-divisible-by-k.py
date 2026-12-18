class Solution:
    def canArrange(self, arr: list[int], k: int) -> bool:
        freq = {}
        pairs = 0
        for x in arr:
            rem = x%k

            comp = (k-rem)%k
            if comp in freq and freq[comp]>0:
                freq[comp]-=1
            else:    
                if rem not in freq:
                    freq[rem] = 1
                else:
                    freq[rem]+=1

        if sum(freq.values())==0:
            return True

        return False                    
        
        