class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        list.sort(nums)

        count = 1
        best = 0
        if len(nums) == 0:
            return 0

        for i in range(len(nums)-1):
            if nums[i+1] == nums[i] + 1 :
                count = count + 1
            
            elif nums[i] == nums[i+1]:
                count = count # incase theres a duplicate
            else:
                if best < count:
                    best = count
                count = 1 #resets to 1 until theres consecutive
        
        best = max(best,count)
        
        return best
        
        #Sorting is O(n), for loop is O(n) both independent of each time compelxity is O(2n) = O(n)
        