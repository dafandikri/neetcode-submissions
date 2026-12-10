class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for word in strs:
            wordLen = len(word)
            result+=f"{wordLen}#{word}"
        return result
    def decode(self, s: str) -> List[str]:
        result = []
        lenWord = 0
        nextWordIndex = 0
        i = 0
        char = ''
        while i < len(s):
            if nextWordIndex == i:
                nextWordIndex = 0
            try:
                if nextWordIndex != 0:
                    continue
                lenWord = lenWord * 10 + int(s[i])
                if s[i+1] == '#':
                    nextWordIndex = i+2+lenWord
                    result.append(s[i+2:i+2+lenWord])
                    lenWord = 0
            except:
                continue
            finally:
                i += 1
        return result


        #6#8#dafa