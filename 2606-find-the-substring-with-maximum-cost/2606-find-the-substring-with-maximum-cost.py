class Solution:
    def maximumCostSubstring(self, s: str, chars: str, vals: list[int]) -> int:
        freq = {}
        for i in range(len(chars)):
            freq[chars[i]] = vals[i]

        curr_sum = 0
        if s[0] in freq:
            max_sum = freq[s[0]]
        else:
            max_sum = ord(s[0])-ord('a')+1

        for i in range(len(s)):
            if s[i] not in freq:
                curr_sum+= ord(s[i])-ord('a')+1
            else:
                curr_sum+=freq[s[i]]

            if curr_sum>max_sum:
                max_sum = curr_sum

            if curr_sum<0:
                curr_sum = 0


        if curr_sum>max_sum:
            max_sum = curr_sum        


        return max_sum                                
        