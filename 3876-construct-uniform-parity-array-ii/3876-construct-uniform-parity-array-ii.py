class Solution:
    def uniformArray(self, nums1: list[int]) -> bool:
        min_odd = float('inf')
        n = len(nums1)
        for i in range(n):
            if nums1[i]%2==1:
                min_odd = min(min_odd,nums1[i])

        if min_odd==float('inf'):
            return True        

        for x in nums1:
            if x%2==0 and x<min_odd:
                return False

        return True                
        