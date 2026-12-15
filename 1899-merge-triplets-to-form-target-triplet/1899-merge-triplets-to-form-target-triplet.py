class Solution:
    def mergeTriplets(self, triplets: list[list[int]], target: list[int]) -> bool:
        selected = []
        xt = False
        yt = False
        zt = False
        for i in range(len(triplets)):
            x = triplets[i][0]
            y = triplets[i][1]
            z = triplets[i][2]
            if x>target[0] or y>target[1] or z>target[2]:
                continue
            else:
                selected.append(i)

        for i in selected:
            x,y,z = triplets[i]
            if x==target[0]:
                xt = True

            if y==target[1]:
                yt = True

            if z==target[2]:
                zt = True


        if xt and yt and zt:
            return True

        return False                    
        

        