class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        self.results = []
        self.target = target
        self.candidates = sorted(candidates)
        self.helper(combo=[], remaining=target, index=0)
        return self.results
    def helper(self, combo, remaining, index):
        if remaining == 0:
            self.results.append(combo[:])
            return 
        if remaining < 0:
            return 
        if remaining < 0 or remaining > 0 and index == len(self.candidates):
            return 
        combo.append(self.candidates[index])
        self.helper(combo, remaining-self.candidates[index], index+1)
        combo.pop()
        i = index
        while index + 1 < len(self.candidates) and self.candidates[index + 1] == self.candidates[i]:
            index = index + 1
        self.helper(combo, remaining, index + 1)