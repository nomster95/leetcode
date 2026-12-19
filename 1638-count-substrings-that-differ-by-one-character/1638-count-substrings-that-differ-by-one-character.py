class Solution:
    def countSubstrings(self, s: str, t: str) -> int:
        count = 0
        for i in range(len(s)):
            for j in range(i,len(s)):
                st_s = s[i:j+1]
                for x in range(len(t)):
                    for y in range(x,len(t)):
                        st_t = t[x:y+1]
                        if len(st_s)==len(st_t):
                            diff = 0
                            for z in range(len(st_s)):
                                if st_s[z]!=st_t[z]:    
                                    diff+=1

                                if diff>1:
                                    break

                            if diff==1:
                                count+=1       
                

        return count                    

                        

        
        