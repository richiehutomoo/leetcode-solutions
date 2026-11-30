class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs: return ""
        prefix = ''
        for i, char in enumerate(strs[0]):
            for j in strs[1:]:
                if i >= len(j) or j[i] != char:
                    return prefix
            prefix += char
        return prefix