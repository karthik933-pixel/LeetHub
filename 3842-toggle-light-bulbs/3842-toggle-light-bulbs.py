class Solution(object):
    def toggleLightBulbs(self, bulbs):
        ht = {}
        for i in bulbs:
            ht[i] = not ht.get(i,False)
        return sorted(i for i,j in ht.items() if j)