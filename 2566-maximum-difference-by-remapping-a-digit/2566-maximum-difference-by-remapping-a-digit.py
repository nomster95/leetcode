class Solution:
    def minMaxDifference(self, num: int) -> int:
        x = str(num)
        max_ele = ""
        min_ele = ""
        mapped_dig_big = ""
        mapped_dig_small = ""
        for i in x:
            if i!="9":
                mapped_dig_big = i
                break

        for i in x:
            if i!="0":
                mapped_dig_small = i
                break

        if mapped_dig_big=="":
            return num 

        if mapped_dig_small=="":
            return int("9"*len(x))           

        for i in x:
            if i==mapped_dig_big:
                max_ele+="9"
            else:
                max_ele+=i    

            if i==mapped_dig_small:
                min_ele+="0"
            else:
                min_ele+=i    

        return int(max_ele)-int(min_ele)



                     




        