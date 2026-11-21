class Solution:
    def maxArea(self, height: list[int]) -> int:
        low,high = 0,len(height)-1
        maxwater =0
        while low<high:
            wd = high -low
            ht=min(height[low],height[high])
            water=wd*ht
            maxwater=max(maxwater,water)
            if height[low]<height[high]:
                low+=1
            else:
                high-=1
        return maxwater