class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dct1 = {}
        dct2 = {}

        for i in s:
            if i not in dct1:
                dct1[i] = 1
            else:
                dct1[i] += 1
        
        for i in t:
            if i not in dct2:
                dct2[i] = 1
            else:
                dct2[i] += 1

        return dct1 == dct2