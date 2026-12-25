class Solution:
    def minOperationsMaxProfit(self, customers: list[int], boardingCost: int, runningCost: int) -> int:
        max_profit = 0
        curr_profit = 0
        best_r = -1
        turns = 1
        i = 0
        wait = 0

        while i<len(customers) or wait>0:
            if i<len(customers):
                wait+=customers[i]
                i+=1

            curr = min(wait,4)
            wait-=curr


            curr_profit+=(curr*boardingCost)-(runningCost)
            if curr_profit>max_profit:
                max_profit = curr_profit
                best_r = turns 

            turns+=1




        return best_r        

                 

            


        

    
        