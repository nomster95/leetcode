class Solution:
    def optimalDivision(self, nums: List[int]) -> str:
        if len(nums)==1:
            return str(nums[0])

        if len(nums)==2:
            return f"{nums[0]}/{nums[1]}"    
        x = nums[0]
        y = []
        for i in nums[1:]:
            y.append(str(i))

        return f"{x}"+"/"+"("+"/".join(y)+")" 
            