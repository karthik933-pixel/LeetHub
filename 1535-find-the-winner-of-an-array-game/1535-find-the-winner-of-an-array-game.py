class Solution(object):
    def getWinner(self, arr, k):
        """
        :type arr: List[int]
        :type k: int
        :rtype: int
        """

        l=0
        m=arr[0]
        for i in arr[1:]:
            if l==k:
                return m
            if m>i:
                l+=1
            else:
                m=i
                l=1
        return m