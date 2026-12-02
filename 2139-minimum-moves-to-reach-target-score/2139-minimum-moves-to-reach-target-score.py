class Solution:
    def minMoves(self, target: int, maxDoubles: int) -> int:
        moves = 0
        limit = 0
        while target!=1:
            if target%2!=0:
                target-=1
                moves+=1
            else:
                if limit<maxDoubles:
                    target = target//2
                    limit+=1
                    moves+=1
                else:
                    moves+=(target-1)
                    break

                

        return moves                    

        