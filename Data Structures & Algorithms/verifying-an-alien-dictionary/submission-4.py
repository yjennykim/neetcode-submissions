class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        mapping = {}
        for i, ch in enumerate("abcdefghijklmnopqrstuvwxyz"):
            alien_ch = order[i]
            mapping[alien_ch] = ch

        for r in range(1, len(words)):
            word1 = words[r-1]
            word2 = words[r]

            broke_early = False
            for i in range(min(len(word1), len(word2))):
                if mapping[word1[i]] < mapping[word2[i]]:
                    # correctly less than
                    broke_early = True
                    break

                if mapping[word1[i]] > mapping[word2[i]]:
                    # incorrectly greater than
                    return False
            
            if not broke_early and len(word1) > len(word2) and word1[:len(word2)] == word2:
                return False
            
        
        return True
