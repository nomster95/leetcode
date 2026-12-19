class Solution:
    def maxDistance(self, nums1: list[int], nums2: list[int]) -> int:
        max_dist = 0
        i,j = 0,0
        while j!=len(nums2) and i!=len(nums1):
            if nums1[i]<=nums2[j]:
                max_dist = max(max_dist,j-i)
                j+=1
            else:
                i+=1


        return max_dist            
        