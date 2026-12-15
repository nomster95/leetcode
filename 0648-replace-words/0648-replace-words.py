class Solution:
    def replaceWords(self, dictionary: list[str], sentence: str) -> str:
        words = sentence.split(" ")
        dictionary.sort(key=len)
        for i in range(len(words)):
            word = words[i]
            for ch in dictionary:
                if word.startswith(ch):
                    words[i] = ch
                    break


        return " ".join(words)           
        