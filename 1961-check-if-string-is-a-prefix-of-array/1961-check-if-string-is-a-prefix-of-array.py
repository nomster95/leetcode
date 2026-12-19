class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(words)
        for i in range(n):
            sentence = "".join(words[:i+1])
            if sentence==s:
                return True

        return False        
        