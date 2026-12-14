class Solution:

    def encode(self, strs: List[str]) -> str:
        x = ""
        for stri in strs:
            x = x + str(stri) + "~"
        
        return x
    

    def decode(self, s: str) -> List[str]:
        newList = []
        x = ""
        #I have a strings and then # to seperate

        #I want to add to x the strings
        for i in s :
            if i == "~":
                newList.append(x)
                x = ""
            else:
                x = x + i
        
        return newList






        return newList
