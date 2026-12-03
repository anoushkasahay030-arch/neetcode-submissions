class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict_anagrams = {} # key is string and value is a list
        ans = []
        n = len(strs)
        for i in range(n):
            sort_str = "".join(sorted(strs[i]))
            if sort_str not in dict_anagrams:
                dict_anagrams[sort_str] = list()

        for i in range(n):
            sort_str = "".join(sorted(strs[i]))
            (dict_anagrams[sort_str]).append(strs[i])

        for key, value in dict_anagrams.items():
            ans.append(value)

        return ans




        