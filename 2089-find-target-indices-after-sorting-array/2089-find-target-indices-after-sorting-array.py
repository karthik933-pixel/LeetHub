class Solution(object):
    def targetIndices(self, nums, target):
        l = e = 0
        for x in nums:
            if x < target:
                l += 1
            elif x == target:
                e += 1
        return list(range(l, l + e))
        