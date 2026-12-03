class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        result = []

        for word in strs:
            count = [0] * 26

            for char in word:
                count[ord(char) - ord("a")] += 1

            key = tuple(count)
            if key in groups:
                result[groups[key]].append(word)
            else:
                result.append([word])
                groups[key] = len(result) - 1

        return result
