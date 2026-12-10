class Solution(object):
    def findMin(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        lp=0
        rp=len(nums)-1
        mid=(lp+rp)//2
        while lp<rp:
            if nums[rp]<nums[mid]:
                nums[mid]=nums[rp]
            if nums[lp]<nums[mid]:
                nums[mid]=nums[lp]
            lp+=1
            rp-=1
        return nums[mid]


                