class Solution:
    def maxScoreSightseeingPair(self, values: list[int]) -> int:
        n = len(values)
        left = [0]*n
        right = [0]*n
        max_left = values[0]
        left[0] = max_left
        for i in range(1,n):
            curr_left = values[i] + i

            left[i] = max(max_left,curr_left)


        max_right = values[n-1] - (n-1)
        right[n-1] = max_right
        for j in range(n-2,-1,-1):
            curr_right = values[j] - j
            max_right = max(max_right,curr_right)

            right[j] = max_right

        best = 0
        for i in range(n-1):
            pair = left[i] + right[i+1]
            best = max(best,pair)

        return best    
            


        