class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        def dfs(i, combo, running):
            if running > target: 
                return
            
            if running == target:
                res.append(combo.copy())
                return
            
            for j in range(i, len(candidates)):
                # allow first combo 
                if j != i and candidates[j] == candidates[j-1]:
                    continue
                
                combo.append(candidates[j])
                dfs(j + 1, combo, running + candidates[j])
                combo.pop()

        dfs(0, [], 0)
        return res
