class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        n = len(shifts)
        suffix = [0]*n
        suffix[n-1] = shifts[n-1]
        for i in range(n-2,-1,-1):
            suffix[i] = shifts[i] + suffix[i+1]

        new_str = ""
        for i in range(n-1,-1,-1):
            new_str+=chr((ord(s[i])-ord("a")+(suffix[i]))%26 +ord("a"))


        return new_str[::-1]       
        