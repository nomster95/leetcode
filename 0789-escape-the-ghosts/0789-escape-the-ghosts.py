class Solution:
    def escapeGhosts(self, ghosts: list[list[int]], target: list[int]) -> bool:
        pac_man_dist = abs(target[0])+abs(target[1])
        
        for a,b in ghosts:
            if abs(target[0]-a)+abs(target[1]-b)<=pac_man_dist:
                return False

        return True        
        