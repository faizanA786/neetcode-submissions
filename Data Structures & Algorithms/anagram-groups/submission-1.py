from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}

        for anagram in strs:
            sorted_anagram = "".join(sorted(anagram))
            if sorted_anagram in result:
                result[sorted_anagram].append(anagram)
            else:
                result[sorted_anagram] = [anagram]

        output = []
        for key, val in result.items():
            sublist = []
            for n in val:
                sublist.append(n)
            output.append(sublist)

        return output
