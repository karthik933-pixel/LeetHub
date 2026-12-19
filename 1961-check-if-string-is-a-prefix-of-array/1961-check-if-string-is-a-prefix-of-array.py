class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        curr=""
        for i in words:
            curr+=i
            if curr==s:
                return True
            if len(curr)>len(s):
                return False
        return False