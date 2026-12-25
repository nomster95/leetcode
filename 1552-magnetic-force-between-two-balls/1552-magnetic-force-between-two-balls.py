class Solution:
    def possible(self,arr,mid,m):
        count = 1
        last = arr[0]

        for i in range(1,len(arr)):
            if (arr[i]-last)>=mid:
                count+=1
                last = arr[i]

            if count>=m:
                return True

        return False            


    def maxDistance(self, position: list[int], m: int) -> int:
        position.sort()
        low = 1
        high = position[-1]-position[0]

        while low<=high:
            mid = (low+high)//2
            if self.possible(position,mid,m):
                ans = mid
                low = mid+1
            else:
                high = mid-1

        return high            
        
        