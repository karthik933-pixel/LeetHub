class Solution(object):
    def canWinNim(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n<=3:
            return True
        if not n%4:
            return False
        return True
            
        
        