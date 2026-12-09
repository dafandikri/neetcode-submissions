import heapq 

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dictFrequentNums = {}
        for i in range(len(nums)):
            if nums[i] not in dictFrequentNums:
                dictFrequentNums[nums[i]] = 0
            dictFrequentNums[nums[i]] += 1
        
        freqList = [[] for i in range(len(nums)+1)]
        for key, value in dictFrequentNums.items():
            freqList[value].append(key)

        result = []
        for i in range(len(freqList)-1, 0, -1):
            for num in freqList[i]:
                if len(result) < k:
                    result.append(num)
        return result