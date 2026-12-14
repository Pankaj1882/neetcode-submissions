class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxa = 0
        current_a = 0
        left = 0
        right = len(heights)-1
        for i in range(len(heights)-1):
            width = right - left
            height = min(heights[left] , heights[right])
            current_a = width * height

            if maxa < current_a:
                maxa = current_a

            if heights[left] < heights[right]:
                left +=1
            elif heights[right] < heights[left]:
                right -=1
            elif heights[right] == heights[left]:
                left +=1
        return maxa

