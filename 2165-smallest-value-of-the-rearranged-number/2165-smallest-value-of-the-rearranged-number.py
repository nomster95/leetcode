class Solution:
    def smallestNumber(self, num: int) -> int:
        if num>0:
            x = str(num)
            zeroes = 0
            st = []
            for i in x:
                if i=="0":
                    zeroes+=1
                else:
                    st.append(i)

            st.sort()
            new = st[0]
            new+=("0"*zeroes)
            for j in range(1,len(st)):
                new+=st[j]

            return int(new)

        elif num<0:
            x = abs(num)
            y = str(x)
            new = list(y)
            new.sort()


            return -int("".join(new[::-1]))  

        else:
            return num      




        