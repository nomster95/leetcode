class Solution:
    def magicalString(self, n: int) -> int:
        magic = "122"
        i = 0
        pt  = 2
        while i!=n:
            if i%2==0:
                if magic[pt]=="2":
                    magic+=("1"*2)
                else:
                    magic+=("1")
            else:
                if magic[pt]=='2':
                    magic+=("2"*2)
                else:
                    magic+="2"

            i+=1  
            pt+=1


        count = 0
        for i in range(n):
            if magic[i]=="1":
                count+=1

        return count                                


                
                    





        