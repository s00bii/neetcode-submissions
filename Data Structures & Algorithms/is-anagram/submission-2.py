class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        t = list(t)
        for char in s:
            if char not in t:
                return False
            else:
                t.remove(char)
        
        return True