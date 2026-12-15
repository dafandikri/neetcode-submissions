class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1
        total = 0
        result = []
        while total != target or len(result) != 2:
            total = numbers[l] + numbers[r]
            if total < target:
                l += 1
                continue
            elif total > target:
                r -= 1
                continue
            elif l != r:
                result.append(l+1)
                result.append(r+1)
                break
        return result
            

