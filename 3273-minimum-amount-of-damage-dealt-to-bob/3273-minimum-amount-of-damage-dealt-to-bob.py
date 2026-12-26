class Solution:
    def minDamage(self, power: int, damage: List[int], health: List[int]) -> int:
        enemy = []
        bob_damage = 0
        for i in range(len(damage)):
            enemy.append([damage[i],health[i]])

        enemy.sort(key=lambda x: x[0]/(ceil(x[1]/power)) , reverse=True)
        total_damage = 0
        for d in range(len(enemy)):
            total_damage+=enemy[d][0]


        for e in range(len(enemy)):
            time = ceil(enemy[e][1]/power)
            bob_damage+=(total_damage)*time
            total_damage-=enemy[e][0]

        return bob_damage    

            



        