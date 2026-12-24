class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # { "act": [] } => { "sorted": [group] }
        dct = {}

        for word in strs:
            sorted_word = "".join(sorted(word))

            if sorted_word not in dct:
                dct[sorted_word] = [word]
            else:
                dct[sorted_word].extend([word])

        return [i for i in dct.values()]