class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        x = 1
        List = []
        for i in range(len(nums)):
            for j in range (len(nums)):
                if i != j:
                    x = x * nums[j]
            List.append(int(x))
            x = 1

        return List 
      
