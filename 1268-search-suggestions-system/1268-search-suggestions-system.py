class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        ans = []
        sort_products = sorted(products)
        for i in range(len(searchWord)):
            word = searchWord[:i+1]
            similar = []
            for ch in sort_products:
                if ch.startswith(word) and len(similar)<3:
                    similar.append(ch)

            ans.append(similar)


        return ans            




        