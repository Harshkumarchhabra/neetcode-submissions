class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxs=float('-inf')
        i=0
        sub=0
        for j in range(len(nums)):
            sub+=nums[j]
            if sub<nums[j]:
                sub=nums[j]
            maxs=max(maxs,sub)
        return maxs