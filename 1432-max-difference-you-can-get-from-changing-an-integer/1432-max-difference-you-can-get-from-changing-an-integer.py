class Solution:
    def maxDiff(self, num: int) -> int:
        x = str(num)
        max_ele = ""
        min_ele = ""
        mapped_dig_big = ""
        mapped_dig_small = ""
        small_index = 0
        used_big = True
        used_small = True
        for i in x:
            if i!="9":
                mapped_dig_big = i
                break

        for i in range(len(x)):
            if x[i]!="1" and x[i]!="0":
                mapped_dig_small = x[i]
                small_index = i
                break

        if mapped_dig_big=="":
            max_ele =  x
            used_big = False

        if mapped_dig_small=="":
            min_ele =  x  
            used_small = False       

        for i in x:
            if not used_big:
                break

            if i==mapped_dig_big:
                max_ele+="9"
            else:
                max_ele+=i  

        for i in x:
            if not used_small:
                break        


            if i==mapped_dig_small:
                if small_index==0:
                    min_ele+="1"
                else:
                    min_ele+="0"    
            else:
                min_ele+=i    

        return int(max_ele)-int(min_ele)
        

        