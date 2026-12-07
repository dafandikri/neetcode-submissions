class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        dictS = {char:0 for char in "abcdefghijklmnopqrstuvwxyz"}
        dictT = {char:0 for char in "abcdefghijklmnopqrstuvwxyz"}
        for char in s:
            dictS[char]+=1
        for char in t:
            dictT[char]+=1

        return dictT == dictS


        