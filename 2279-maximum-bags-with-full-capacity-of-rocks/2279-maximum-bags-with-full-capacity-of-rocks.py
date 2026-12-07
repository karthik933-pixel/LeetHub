class Solution(object):
    def maximumBags(self, capacity, rocks, additionalRocks):
        """
        :type capacity: List[int]
        :type rocks: List[int]
        :type additionalRocks: int
        :rtype: int
        """
        l=[]
        for i in range(len(rocks)):
            x=capacity[i]-rocks[i]
            l.append(x)
        l.sort()
        n=0
        for i in l:
            if additionalRocks>=i:
                additionalRocks-=i
                n+=1
            else:
                break
        return n