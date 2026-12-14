class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #index difference is x 
        #height is max between both
        volume = 0 
        final = 0
        first = 0
        last = len(heights)-1

        while first<last:
            volume = min(heights[first],heights[last])*(last-first)
            final = max(final,volume)
            if heights[first] < heights[last]:
                first +=1
            else:
                last -=1
        
        


        return final
                
        