class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        seen=Counter(nums)
        for i in nums:
            if seen[i]==1:
                return i