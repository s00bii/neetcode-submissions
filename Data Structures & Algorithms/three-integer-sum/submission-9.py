class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []

        i = 0
        k = len(nums) -1 
        #Find j's that work for specific i and k 
        j = 1
        list.sort(nums)
        while i < k:
            while j < k:
                sum = nums[i] + nums[j] + nums[k] 
                if sum < 0:
                    j = j + 1
                if sum == 0:
                    result.append([nums[i],nums[j],nums[k]])
                    k = k - 1
                if sum>0:
                    k = k -1
            i = i + 1
            j = i + 1
            k = len(nums) -1


        
        final = []

        for r in result:
            if r not in final:
                final.append(r)
        
        return final

