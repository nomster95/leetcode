class Solution:
    def decryptMessage(self, s: str) -> str:
        words = s.split()
        ans = []
        for x in words:
            new_word = ""
            new = x.split("#")
            shift = int(new[1])%26
            for ch in new[0]:
                new_char = chr((ord(ch)-ord("a")-shift)%26 + ord('a'))
                new_word+=new_char

            ans.append(new_word)


        return " ".join(ans)        




        