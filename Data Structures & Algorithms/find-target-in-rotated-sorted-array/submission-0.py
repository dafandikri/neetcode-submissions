class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        while l < r:
            m = (r + l) // 2
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        pivot = l

        def binarySearch(l: int, r: int, target: int) -> int:
            while l <= r:
                m = (r + l) // 2
                if nums[m] == target:
                    return m
                elif nums[m] < target:
                    l = m + 1
                elif nums[m] > target:
                    r = m - 1
            return -1

        result = binarySearch(0, pivot - 1, target)
        if result != -1:
            return result
        else:
            return binarySearch(pivot, len(nums) - 1, target)


        