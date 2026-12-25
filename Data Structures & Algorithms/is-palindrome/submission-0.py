class Solution:
    def isPalindrome(self, s: str) -> bool:
        newStr = ""
        s = s.lower()

        for i in s:
            if i.isalnum():
                newStr += i
        
        return newStr == newStr[::-1]