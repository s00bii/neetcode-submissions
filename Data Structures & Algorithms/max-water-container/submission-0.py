class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #index difference is x 
        #height is max between both
        volume = 0 
        final = 0
        last = len(heights)-1
        for i in range(last):
            for j in range(last - i):
                k = last - j
                volume = min(heights[i],heights[k])*(k-i)
                final = max(volume,final)
        


        return final
                
        