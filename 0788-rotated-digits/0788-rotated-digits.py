class Solution:
    def rotatedDigits(self, n: int) -> int:
        count = 0
        invalid = {3,4,7}
        for i in range(1,n+1):
            x = str(i)
            y = ""
            valid = True
            for j in x:
                if int(j) in invalid:
                    valid = False
                    break
                elif int(j)==2:
                    y+="5"
                elif int(j)==5:
                    y+="2"
                elif int(j)==6:
                    y+="9"
                elif int(j)==9:
                    y+="6"    
                else:
                    y+=j

            if x!=y and valid:
                count+=1



                

        return count                


                    
            
        