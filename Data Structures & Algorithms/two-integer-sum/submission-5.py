class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            complNum = target - nums[i]
            if complNum in seen:
                return [seen[complNum], i]
            seen[nums[i]] = i
