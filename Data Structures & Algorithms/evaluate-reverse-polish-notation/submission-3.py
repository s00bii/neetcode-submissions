class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        nums = []
        ops = ["+","-","*","/"] #saving if theres a way to unstringafy the operators
        num = 0

        for i in tokens:
            if i == "+":
                num = int(nums[-2]) + int(nums[-1])
                nums.pop()
                nums.pop()
                nums.append(num)
            elif i == "-":
                num = int(nums[-2]) - int(nums[-1])
                nums.pop()
                nums.pop()
                nums.append(num)
            elif i == "*":
                num = int(nums[-2]) * int(nums[-1])
                nums.pop()
                nums.pop()
                nums.append(num)
            elif i == "/":
                num = int(nums[-2])/int(nums[-1])
                nums.pop()
                nums.pop()
                nums.append(num)
            else:
                nums.append(i)
        
        num = int(nums[0])
        
        return num

        