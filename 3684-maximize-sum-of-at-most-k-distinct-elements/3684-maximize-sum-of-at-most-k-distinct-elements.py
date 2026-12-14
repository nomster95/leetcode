class Solution:
    def maxKDistinct(self, nums: List[int], k: int) -> List[int]:
        ans = set()
        nums.sort(reverse=True)
        count = 0
        for i in nums:
            if i not in ans:
                ans.add(i)
                count+=1

            if count==k:
                break

        return sorted(ans,reverse=True)            
        

        