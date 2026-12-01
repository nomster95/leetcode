import heapq
class Solution:
    def maxScore(self, nums1: list[int], nums2: list[int], k: int) -> int:
        pairs = []
        for i in range(len(nums1)):
            pairs.append((nums1[i],nums2[i]))

        p = sorted(pairs, key = lambda x:x[1] , reverse=True)

        h = []
        curr_sum = 0
        maxScore = 0
        for x,y in p:
            curr_sum+=x
            heapq.heappush(h,x)

            if len(h)>k:
                smallest  = heapq.heappop(h)
                curr_sum-=smallest

            if len(h)==k:
                maxScore = max(maxScore,curr_sum*y)


        return maxScore            
        