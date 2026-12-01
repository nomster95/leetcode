from collections import deque
class Solution:
    def findWinningPlayer(self, arr: List[int], k: int) -> int:
        if k>=len(arr):
            x =  max(arr)
            return arr.index(x)


        dq = deque((val,i) for i,val in enumerate(arr))
        prev_winner = dq[0] if dq[0][0]>dq[1][0] else dq[1]
        streak = 0
        
        while streak!=k:
                x = dq.popleft()
                y = dq.popleft()
                if x[0]>y[0]:
                    winner = x
                    dq.append(y)
                    dq.appendleft(x)
                else:
                    winner = y
                    dq.append(x)
                    dq.appendleft(y)

    
                if winner[1]==prev_winner[1]:
                    streak+=1
                else:
                    prev_winner = winner
                    streak = 1

        return winner[1]


    
        
            
        