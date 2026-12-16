class Solution(object):
    def minOperations(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        operation=0

        if len(nums) == 1:
            return operation
        
        for i in range(len(nums)-1):
            if nums[i+1] <= nums[i]:
                operation += nums[i]-nums[i+1]+1
                nums[i+1] += nums[i]-nums[i+1]+1
                
        return operation