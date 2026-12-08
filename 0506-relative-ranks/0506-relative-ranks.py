import heapq
class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        freq = {}
        h = []
        for x in score:
            heapq.heappush(h,-x)

        for i in range(1,len(score)+1):
            num = -heapq.heappop(h)
            freq[num] = str(i)


        ans = []
        for i in score:
            val = freq[i]
            if val=="1":
                ans.append("Gold Medal")
            elif val=="2":
                ans.append("Silver Medal")
            elif val=="3":
                ans.append("Bronze Medal")
            else:
                ans.append(val)     

        return ans                      

    


        