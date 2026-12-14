class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

       # for i in range(len(numbers)):
          #  for j in range(len(numbers)-i):
              #  if numbers[i] + numbers[j+i] == target:
                   # return [i+1,j+i+1]

    
        fp = 0
        lp = len(numbers)-1
    
        while True:
            sum = numbers[fp] + numbers[lp]
            if sum == target:
                return [fp+1,lp+1]
            if sum < target:
                fp = fp+1
            if sum > target:
                lp = lp-1
        
        