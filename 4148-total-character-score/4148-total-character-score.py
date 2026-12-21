class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        freq = {}
        score = 0
        for i in range(len(chars)):
            freq[chars[i]] = limits[i]

        for x in word:
            if x in freq and freq[x]>0:
                freq[x]-=1
                score+=1  

        return score          
        