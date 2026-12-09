class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        freq = {}
        for a,b in mappings:
            if a not in freq:
                freq[a] = {b}
            else:
                freq[a].add(b)            

        k = len(sub)
        for i in range(len(s)-k+1):
            is_match = True
            st = s[i:i+k]
            l = 0
            for j in range(k):
                if sub[j]==st[j]:
                    continue
                elif sub[j] in freq and st[j]  in freq[sub[j]]: 
                    continue
                else:
                    is_match = False
                    break    
    
                    
            if is_match:
                return True


        return False                    
                    
                



                



                







       

        