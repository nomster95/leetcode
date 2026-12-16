class Solution:
    def executeInstructions(self, n: int, startPos: list[int], s: str) -> list[int]:
        ans = [0]*len(s)
        for i in range(len(s)):
            dx = startPos[0]
            dy = startPos[1]
            score = 0
            index = i
            for x in s[index:]:
                if x=="R":
                    dy+=1
                elif x=="L":
                    dy-=1
                elif x=="U":
                    dx-=1
                else:
                    dx+=1

                if dx<0 or dx>=n or dy<0 or dy>=n:
                    break

                score+=1
            
            ans[i] = score


        return ans                    


            
        