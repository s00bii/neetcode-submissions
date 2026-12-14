class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
    

        result = []
        nums.sort()

        for a in range(len(nums)-1):
            
            if a>0 and nums[a] == nums[a-1]:
                continue
            b = a + 1
            c = len(nums)-1
        

            while b < c:
                threeSum = nums[a] + nums[b] + nums[c]
                if threeSum<0:
                    b += 1
                elif threeSum>0:
                    c -= 1
                else:
                    result.append([nums[a], nums[b], nums[c]])
                    b += 1
                    while nums[b] == nums[b-1] and b<c:
                        b +=1
        
        
        return result 
        











