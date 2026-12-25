class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = strs[0]
        
        for i in range(1,len(strs)):
            for j in range(min(len(prefix),len(strs[i]))):
                if strs[i][j] != prefix[j]:
                    prefix = prefix[:j]
                    break
            if len(prefix) > len(strs[i]):
                prefix = prefix[:len(strs[i])]
        
        return prefix
