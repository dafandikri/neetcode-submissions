class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleanText = ''.join(char for char in s if char.isalnum() == True)
        reversedCleanText = cleanText[::-1]
        if reversedCleanText.lower() == cleanText.lower():
            return True
        else:
            return False
