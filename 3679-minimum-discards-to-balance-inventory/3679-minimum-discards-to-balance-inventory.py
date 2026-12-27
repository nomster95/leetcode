class Solution:
    def minArrivalsToDiscard(self, arrivals: List[int], w: int, m: int) -> int:
        discard = 0
        l,r = 0,0
        freq = {}
        seen = set()

        while r<len(arrivals):
            if arrivals[r] not in freq:
                freq[arrivals[r]] = 1
            else:
                freq[arrivals[r]]+=1

            if r-l+1>w:
                if l not in seen:
                    freq[arrivals[l]]-=1
                    if freq[arrivals[l]]==0:
                        del freq[arrivals[l]]

                l+=1    
                
    

            if freq[arrivals[r]]>m:
                discard+=1
                seen.add(r)
                freq[arrivals[r]]-=1
                if freq[arrivals[r]]==0:
                    del freq[arrivals[r]]
                
                     

                
            
            r+=1


        return discard                        


        