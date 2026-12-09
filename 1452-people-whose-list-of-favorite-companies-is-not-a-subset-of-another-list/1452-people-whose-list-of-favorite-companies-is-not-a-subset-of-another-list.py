class Solution:
    def peopleIndexes(self, favoriteCompanies: list[list[str]]) -> list[int]:
        n = len(favoriteCompanies)
        final = []
        for i in range(n):
            not_subset = True
            for j in range(n):
                if i==j:
                    continue


                ans = 0    
                x = favoriteCompanies[i]
                y = set(favoriteCompanies[j])
                if len(y)<len(x):
                    continue

                for k in x:
                    if k in y:
                        ans+=1    

                if ans==len(x):
                    not_subset = False


            if not_subset:
                final.append(i)


        return final        




        