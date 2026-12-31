class Solution:
    def canConvertString(self, s: str, t: str, k: int) -> bool:
        check = 0
        if len(s)!=len(t):
            return False

        freq = {}    


        for i in range(len(s)):
            if s[i]==t[i]:
                continue
            else:
                shift  = (ord(t[i])-ord(s[i]))%26
                if shift not in freq:
                    freq[shift] = 1
                else:
                    freq[shift]+=1

                check = shift + 26*(freq[shift]-1)  
                if check>k:
                    return False

                
                        
                


        return True                    
        