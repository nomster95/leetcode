class Solution:
    def countCompleteDayPairs(self, hours: List[int]) -> int:
        freq = {}
        pairs = 0
        for x in hours:
            rem = x%24

            comp = (24-rem)%24
            if comp in freq:
                pairs+=freq[comp]

            if rem not in freq:
                freq[rem] = 1
            else:
                freq[rem]+=1

        return pairs                
        
        