class Solution:
    def maximumNumber(self, num: str, change: list[int]) -> str:
        new_num = ""
        start = None
        for i in range(len(num)):
            x = int(num[i])
            if x<change[x]:
                start = i
                break

        mapped = True
        if start==None:
            return num

        for i in range(len(num)):
            x = int(num[i])
            if i<start:
                new_num+=num[i]
            elif i==start:
                new_num+=str(change[x])    
            else:
                if x<=change[x] and mapped:
                    new_num+=str(change[x])
                else:
                    mapped = False
                    new_num+=num[i]

        return new_num                         






        