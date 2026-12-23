class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = defaultdict(list)
        for i in range(len(strs)):
            m["".join(sorted(strs[i]))].append(i)
        result = []
        for key, value in m.items():
            l = []
            for i in range(len(value)):
                l.append(strs[value[i]])
            result.append(l)
        return result