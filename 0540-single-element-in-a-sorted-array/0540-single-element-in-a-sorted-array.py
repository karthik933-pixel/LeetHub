class Solution(object):
    def singleNonDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        lp = 0
        rp = len(nums) - 1
        while lp < rp:
            mid = (lp + rp) // 2
            if mid % 2 == 1:
                mid -= 1
            if nums[mid] == nums[mid + 1]:
                lp = mid + 2
            else:
                rp = mid
        return nums[lp]