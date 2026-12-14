class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        count = 0
        maximum = max(piles)
        minimum = 1
        k = math.ceil((maximum+minimum)/2)
        bestk = k


        #check every iteration until it works in h time
        while k <= maximum:
            for i in piles:
                count += math.ceil(i/k)
            if count <= h:
                bestk = k
                maximum = k-1
                k = math.ceil((maximum+minimum)/2)
            elif count > h:
                minimum = k+1
                k = math.ceil((maximum+minimum)/2)

             
            count = 0

        return bestk
            

        

            




        