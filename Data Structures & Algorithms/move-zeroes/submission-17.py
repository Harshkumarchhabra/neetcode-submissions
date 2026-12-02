class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        i=0
        for j in range(1,len(nums)):
            if nums[i]==0:
                if nums[j]!=0:
                    nums[i]=nums[j]
                    nums[j]=0
                    i+=1
                else:
                    j+=1
            else:
                i+=1