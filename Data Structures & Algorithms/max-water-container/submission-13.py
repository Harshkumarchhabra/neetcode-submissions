class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxw=0
        l,r=0,len(heights)-1
        while l<r:
            water=(r-l)*min(heights[r],heights[l])
            maxw=max(water,maxw)
            if heights[r]>heights[l]:
                l+=1
            else:
                r-=1
        return maxw