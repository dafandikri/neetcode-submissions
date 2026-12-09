class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramDict = {char:0 for char in "abcdefghijklmnopqrstuvwxyz"}
        alphabetCount = ()
        nestedAnagaramDict = {}
        for i, word in enumerate(strs):
            for char in word:
                anagramDict[char] += 1
            alphabetCount = tuple(anagramDict.values())
            if alphabetCount not in nestedAnagaramDict:
                nestedAnagaramDict[alphabetCount] = []
            nestedAnagaramDict[alphabetCount].append(i)
            alphabetCount = ()
            anagramDict = {char:0 for char in "abcdefghijklmnopqrstuvwxyz"}
        indices = list(nestedAnagaramDict.values())
        result = []
        counter = 0
        for i in range(len(indices)):
            result.append([])
            for j in range(len(indices[i])):
                result[i].append(strs[indices[i][j]])
        return result
        

