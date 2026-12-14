class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        for i in range(len(numbers)):
            for j in range(len(numbers)-i):
                if numbers[i] + numbers[j+i] == target:
                    return [i+1,j+i+1]
        