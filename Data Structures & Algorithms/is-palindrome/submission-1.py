class Solution:
    def isPalindrome(self, s: str) -> bool:

        c = ""
        for letter in s:
            if letter.isalpha() or letter.isdigit():
                c = c + letter.lower()


        for i in range(len(c)):
            j = len(c) - i - 1
            if c[i] != c[j]:
                return False
        
        return True
        