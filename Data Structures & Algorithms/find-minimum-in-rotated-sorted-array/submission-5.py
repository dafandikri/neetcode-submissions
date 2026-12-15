import heapq

class Solution:
    def findMin(self, nums: List[int]) -> int:
        mid = len(nums) // 2
        right = len(nums) - 1
        result = 0
        if nums[mid] > nums [right]:
            result = nums[mid]
            for num in nums[mid:right+1]:
                if num < result:
                    result = num
        else:
            result = nums[0]
            for num in nums[0:mid+1]:
                if num < result:
                    result = num
        return result