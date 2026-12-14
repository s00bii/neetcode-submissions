class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        j = 0
        left = 0
        right = len(matrix[j]) - 1

        for i in range(len(matrix)):
            left = 0
            right = len(matrix[j]) -1
            mid = int((left+right)/2)

            while left <= mid and mid<=right:
                if target < matrix[j][mid]:
                    right = mid-1
                elif target > matrix[j][mid]:
                    left = mid + 1
                elif target == matrix[j][mid]:
                    return True
                mid = int((left+right)/2)
                
            j += 1

        
        
        return False
 

