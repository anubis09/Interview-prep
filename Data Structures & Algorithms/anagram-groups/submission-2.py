class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for s in strs:
            counter = [0] * 26
            for c in s.lower():
                index = ord(c) - ord("a")
                counter[index] += 1
            counter = tuple(counter)
            if not anagrams.get(counter):
                anagrams[counter] = [s]
            else:
                anagrams[counter].append(s)
        
        return list(anagrams.values())

        