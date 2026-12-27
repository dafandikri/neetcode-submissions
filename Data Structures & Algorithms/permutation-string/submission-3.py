class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freqListS1 = {char:0 for char in "abcdefghijklmnopqrstuvwxyz"}
        freqListS2 = {char:0 for char in "abcdefghijklmnopqrstuvwxyz"}

        for char in s1:
            freqListS1[char] += 1

        l = 0
        r = 0

        while r < len(s2):
            if r - l + 1 <= len(s1):
                freqListS2[s2[r]] += 1
                r += 1
            else:
                if freqListS2 == freqListS1:
                    return True
                freqListS2[s2[l]] -= 1
                l += 1
        if freqListS2 == freqListS1:
            return True
        else:
            return False            