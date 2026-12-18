class Solution:
    def numPairsDivisibleBy60(self, time: list[int]) -> int:
        freq = {}
        pairs = 0
        for x in time:
            rem = x%60
            comp = (60-rem)%60
            if comp in freq:
                pairs+=freq[comp]
                

            if rem not in freq:
                freq[rem] = 1
            else:
                freq[rem]+=1

            
        return pairs            



        