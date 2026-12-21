class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        shortest_str = strs[0]
        for word in strs:
            if len(word) < len(shortest_str):
                shortest_str = word
        longest_common_prefix = ""
        flag = False
        for i in range(len(shortest_str)):
            single_char = shortest_str[i]
            for word in strs:
                if word[i] != single_char:
                    flag = True
            if not flag:
                longest_common_prefix += single_char
        return longest_common_prefix
