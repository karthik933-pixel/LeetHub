class Solution(object):
    def mostCommonWord(self, paragraph, banned):
        """
        :type paragraph: str
        :type banned: List[str]
        :rtype: str
        """
        b = set(banned)
        cnt = {}
        for w in "".join(c.lower() if c.isalnum() else " " for c in paragraph).split():
            if w not in b:
                cnt[w] = cnt.get(w, 0) + 1
        return max(cnt, key=cnt.get)
        