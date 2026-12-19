class Solution:
    def minSwapsCouples(self, row: list[int]) -> int:
        i = 0
        swaps = 0
        while i!=len(row):
            partner = row[i]^1
            if row[i+1]==partner:
                i+=2
            else:
                ptr = i+1
                while row[ptr]!=partner:
                    ptr+=1

                row[i+1],row[ptr] = row[ptr],row[i+1]
                swaps+=1

        return swaps               
        