class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        shortest_str = strs[0]
        for i in range(1, len(strs)):
            if len(strs[i]) < len(shortest_str):
                shortest_str = strs[i]
        largest_common_prefix = ""
        flag = 0
        for i in range(len(shortest_str)):
            single_char = shortest_str[i]
            for word in strs:
                if word[i] != single_char:
                    flag = 1
                    break
            if not flag:
                largest_common_prefix += single_char
        return largest_common_prefix
