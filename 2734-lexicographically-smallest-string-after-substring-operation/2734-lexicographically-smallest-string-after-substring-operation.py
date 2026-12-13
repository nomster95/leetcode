class Solution:
    def smallestString(self, s: str) -> str:
        new_str = ""
        n = len(s)
        start = float('inf')
        for i in range(n):
            if s[i]!="a":
                start = i
                break

        if start==float('inf'):
            return ("a"*(n-1))+"z"

        shift = True            

        for i in range(n):
            if i<start:
                new_str+=s[i]
            else:
                if s[i]!="a" and shift:
                    new_str+=chr(ord(s[i]) - ord("a") - 1 + ord("a"))  
                else:
                    shift = False
                    new_str+=s[i]

        
        return new_str                    






        