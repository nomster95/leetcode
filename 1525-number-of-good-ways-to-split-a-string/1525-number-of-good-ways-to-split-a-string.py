class Solution:
    def numSplits(self, s: str) -> int:
        freq1 = {}
        freq2 = {}
        ans = 0
        for i in s:
            if i not in freq1:
                freq1[i] = 1
            else:
                freq1[i]+=1

        for ch in s:
            if ch not in freq2:
                freq2[ch] = 1
            else:
                freq2[ch]+=1

            freq1[ch]-=1
            if freq1[ch]==0:
                del freq1[ch]

            if len(freq1)==len(freq2):
                ans+=1

        return ans                            




        
        