class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) < 2:
            return len(s)
        l=0
        r=1
        sSet = set()
        sSet.add(s[l])
        result = 1
        while r < len(s):
            sSet.add(s[r])
            if len(sSet) < r-l+1:
                sSet.remove(s[l])
                l += 1
            else:
                result = max(result, len(sSet))
                r += 1
        return result
