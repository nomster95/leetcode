class Solution:
    def digArtifacts(self, n: int, artifacts: list[list[int]], dig: list[list[int]]) -> int:
        digs = set()
        for x,y in dig:
            digs.add((x,y))
        count = 0


        for ch in range(len(artifacts)):
            r1 = artifacts[ch][0]
            r2 = artifacts[ch][2]
            c1 = artifacts[ch][1]
            c2 = artifacts[ch][3]
            extracted = True

            for i in range(r1,r2+1):
                for j in range(c1,c2+1):
                    if (i,j) not in digs:
                        extracted = False
                        break

                if not extracted:
                    break        

            if extracted:
                count+=1




        return count
        

        