class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height)-1
        leftMax = height[l]
        rightMax = height[r]
        water = 0

        while l < r:
            if leftMax <= rightMax:
                l += 1
                leftMax = max(height[l],leftMax)
                water += max(leftMax - height[l],0)
            else:
                r -= 1
                rightMax = max(height[r], rightMax)
                water += max(rightMax - height[r],0)
        
        return water
            
            
            

        