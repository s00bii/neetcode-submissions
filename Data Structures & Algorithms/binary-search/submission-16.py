class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)-1
        left = 0
        right = n
        half = int((left + right)/2)

        while half <= right and half >= left:
            if target > nums[half]:
                left = half + 1
            elif target < nums[half]:
                right = half - 1
            elif target == nums[half]:
                return half
            half = int((left + right)/2)
        return -1
            

