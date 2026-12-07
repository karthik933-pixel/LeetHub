class Solution(object):
    def percentageLetter(self, s, letter):
        """
        :type s: str
        :type letter: str
        :rtype: int
        """
        freq=0
        if not s:
            return 0
        for i in s:
            if i==letter:
                freq+=1
        return (freq*100//len(s))