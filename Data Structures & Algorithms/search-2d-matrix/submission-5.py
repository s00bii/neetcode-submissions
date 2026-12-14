class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        j = 0
        left = 0
        right = len(matrix[j]) - 1
        mid = int((left+right)/2)

        down = 0
        up = len(matrix)-1
        center = int((up+down)/2)
        #Binary Search the Outer List
        while down <= up:
            if target < matrix[center][0]:
                up = center-1
            elif target > matrix[center][0]:
                down = center + 1
            elif target >= matrix[center][0] and target <= matrix[center][right]:
                break
            center = int((up+down)/2)
        
        j = center

        
        
        #Once found, Binary search the InnerList
        while left <= mid and mid<=right:
            if target < matrix[j][mid]:
                right = mid-1
            elif target > matrix[j][mid]:
                left = mid + 1
            elif target == matrix[j][mid]:
                return True
            mid = int((left+right)/2)
                

        
        
        return False
 

