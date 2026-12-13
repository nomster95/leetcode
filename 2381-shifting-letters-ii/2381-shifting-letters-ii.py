class Solution:
    def shiftingLetters(self, s: str, shifts: list[list[int]]) -> str:
        n = len(s)
        diff = [0]*(n+1)

        for start,end,direction in shifts:
            if direction==1:
                diff[start]+=1
                diff[end+1]-=1
            else:
                diff[start]-=1
                diff[end+1]+=1

        shift = 0
        new_str = ""
        for i in range(n):
            shift+=diff[i]

            new_str+=chr((ord(s[i])-ord("a")+shift)%26 + ord("a"))

        return new_str    


        
        