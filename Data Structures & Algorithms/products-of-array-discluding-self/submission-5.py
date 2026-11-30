class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left=[1]*len(nums)
        right=[1]*len(nums)
        res=[1]*len(nums)
        prod=1
        for i in range(1,len(left)):
            # left[1]=nums[0]
            prod=nums[i-1]*prod
            left[i]=prod
        prod1=1
        for j in range(len(right)-2,-1,-1):
            # right[len(right)-2]=nums[len(nums)-1]
            prod1=nums[j+1]*prod1
            right[j]=prod1
        
        for i in range(len(nums)):
            res[i]=left[i]*right[i]
        return res