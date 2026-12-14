class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash = {}
        for i in nums:
            if i not in hash:
                hash[i] = 0;
            if i in hash:
                hash[i] += 1
            
        tempDict = dict(sorted(hash.items(), key=lambda x: x[1]))
        List = []
        for key in tempDict:
            List.append(key)
        
        finalList = []
        while k > 0:
            finalList.append(List[len(List)-k])
            k = k-1

        return finalList
        

        


    
        



        