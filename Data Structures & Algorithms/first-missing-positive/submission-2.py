class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        for i in range(1,len(nums)+2):
            if i in numsSet:
                continue
            else:
                break
        return i