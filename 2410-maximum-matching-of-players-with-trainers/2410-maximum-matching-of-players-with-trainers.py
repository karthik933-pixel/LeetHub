class Solution:
    def matchPlayersAndTrainers(self, players: list[int], trainers: list[int]) -> int:        
        trainers.sort()
        players.sort()
        p,t,c = 0,0,0

        while p < len(players) and t < len(trainers):
            if players[p] <= trainers[t]:
                p += 1
                t += 1
                c += 1
            else:
                t += 1
        
        return c
