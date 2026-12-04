class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:

        nums = [abs(x) for x in nums]
        nums.sort()
        
        return (-sum(x**2 for x in nums[0:(len(nums)//2)]) + sum(x**2 for x in nums[len(nums)//2:]))
        