import heapq
class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        h = []
        ans = []
        for i in arr:
            heapq.heappush(h,(abs(x-i),i))

        y = 0
        while y!=k:
            ele = heapq.heappop(h)[1]
            ans.append(ele)
            y+=1

        ans.sort()  
        return ans  
                
        