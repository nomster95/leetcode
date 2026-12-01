import heapq
class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:
        pairs = []
        for i in range(len(capital)):
            pairs.append((capital[i],profits[i]))

        p = sorted(pairs, key=lambda x:x[0])
        h = []

        i = 0
        for _ in range(k):
            while i<len(capital) and p[i][0]<=w:
                heapq.heappush(h,-p[i][1])
                i+=1

            if not h:
                break

            profit = -heapq.heappop(h)   
            w+=profit



        return w    






        