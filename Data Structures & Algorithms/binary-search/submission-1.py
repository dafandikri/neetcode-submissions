class Solution:
    def search(self, nums: List[int], target: int) -> int:
        result = -1
        l = 0
        r = len(nums)
        while l < r:
            mid = (l + r) // 2
            if target < nums[mid]:
                r = mid
            elif target > nums[mid]:
                l = mid + 1
            elif target == nums[mid]:
                result = mid
                break
        return result