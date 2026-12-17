class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stackTemp = []
        result = [0] * len(temperatures) 
        for i in range(len(temperatures)):
            while stackTemp and temperatures[i] > stackTemp[-1][0]:
                temp = stackTemp.pop()
                result[temp[1]] = i - temp[1]
            stackTemp.append((temperatures[i], i))
        return result