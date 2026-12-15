class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = 1
        result = []
        zeroInNums = False
        for num in nums:
            if num != 0:
                total = total * num
            else:
                zeroInNums = True
        
        if sum(x == 0 for x in nums) > 1:
            total = 0
        
        for i in range(len(nums)):
            if zeroInNums:
                if nums[i] != 0:
                    result.append(0)
                else:
                    result.append(total)
            else:
                result.append(total // nums[i])
        
        return result