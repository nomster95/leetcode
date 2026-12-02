class Solution:
    def numOfBurgers(self, tomatoSlices: int, cheeseSlices: int) -> list[int]:
        x = ((tomatoSlices)//2)-cheeseSlices
        y = (2*cheeseSlices)-(tomatoSlices//2)


        if x>=0 and y>=0 and (4*x)+(2*y)==tomatoSlices and x+y==cheeseSlices:
            return [x,y]

        return []    
        

        
        