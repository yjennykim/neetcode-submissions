class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        for c in range(len(strs[0])):
            for i in range(1, len(strs)):
                if c >= len(strs[i]) or c >= len(strs[i-1]) or strs[i][c] != strs[i-1][c]:
                    return strs[0][:c]
        
        return strs[0]

        