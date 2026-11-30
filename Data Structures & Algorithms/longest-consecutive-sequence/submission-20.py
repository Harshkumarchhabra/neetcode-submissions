class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen=set(nums)
        maxcount=0
        for i in nums:
            count=1
            if i-1  not in seen:
                j=i
                while  j+1 in seen:
                    count+=1
                    j+=1
                maxcount=max(maxcount,count)
        return maxcount