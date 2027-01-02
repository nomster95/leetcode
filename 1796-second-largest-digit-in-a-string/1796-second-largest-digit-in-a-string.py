class Solution:
    def secondHighest(self, s: str) -> int:
        lst = []
        for x in s:
            if x.isdigit() and int(x) not in lst:
                lst.append(int(x))

        lst.sort(reverse=True)
        if len(lst)>=2:
            return lst[1]

        return -1    

                



        