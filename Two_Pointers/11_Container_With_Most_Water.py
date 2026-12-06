class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height)-1
        maxarea =0
        while right>left:
            area = min(height[left],height[right])*(right-left)
            maxarea = max(maxarea,area)
            if height[left]<height[right]:
                left += 1
            elif height[left]>height[right]:
                right -= 1
            else:
                left += 1
        return maxarea
