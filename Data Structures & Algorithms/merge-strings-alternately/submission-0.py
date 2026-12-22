class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n1 = len(word1)
        n2 = len(word2)
        alt = []
        
        i = 0
        while i < min(n1, n2):
            alt.append(word1[i])
            alt.append(word2[i])
            i += 1
        
        while i < n1:
            alt.append(word1[i])
            i += 1

        while i < n2:
            alt.append(word2[i])
            i += 1
        
        return ''.join(alt)
        