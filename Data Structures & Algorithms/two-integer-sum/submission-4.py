class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dictNums = {i:nums[i] for i in range(len(nums))}
        dictNumsValueList = list(dictNums.values())
        for i in range (len(nums)):
            complNum = target - nums[i]
            try: indexOfComplNum = dictNumsValueList.index(complNum)
            except: return []
            if indexOfComplNum != -1:
                if i == indexOfComplNum:
                    try: [i, dictNumsValueList[i+1:].index(complNum)]
                    except: return []
                return [i, indexOfComplNum]
        return []
