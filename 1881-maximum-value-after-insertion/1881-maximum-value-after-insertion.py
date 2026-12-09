class Solution:
    def maxValue(self, n: str, x: int) -> str:
        
        new_num = ""
        if n[0]!="-":
            not_used = True
            new_pos_num = ""
            for i in n:
                if not_used and x>int(i):
                    new_pos_num+=str(x)
                    not_used = False
                    new_pos_num+=i
                else:
                    new_pos_num+=i

            if not_used:
                new_pos_num+=str(x)        

        

            return new_pos_num            
                

        else:
            new_neg_num = "-"
            not_used = True
            for i in n[1:]:
                if not_used and x<int(i):
                    new_neg_num+=str(x)
                    not_used = False
                    new_neg_num+=i
                else:
                    new_neg_num+=i

            if not_used:
                new_neg_num+=str(x)        

            return new_neg_num            

                        
                    


        
        