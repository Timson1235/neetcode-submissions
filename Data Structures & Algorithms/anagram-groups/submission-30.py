class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strs_sorted = {}
        for i in range(len(strs)):
            key = "".join(sorted(strs[i]))
            if key not in strs_sorted:
                strs_sorted[key] = []
            strs_sorted[key].append(strs[i])
            Liste = list(strs_sorted.values())
        return Liste
        